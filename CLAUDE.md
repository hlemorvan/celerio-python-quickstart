# CLAUDE.md — celerio-python-quickstart

## Structure du projet

```
celerio-python-quickstart/
├── pack-python/                    # Pack de templates Velocity → Python
│   ├── pom.xml
│   ├── META-INF/celerio-pack.xml   # Descripteur du pack (packDescription2 REQUIS sinon NPE)
│   └── celerio/pack-python/
│       ├── main.py.p.vm            # FastAPI app (généré une fois)
│       ├── database.py.p.vm        # SQLAlchemy Base + SessionLocal (généré une fois)
│       ├── config.py.p.vm
│       ├── security.py.p.vm
│       ├── requirements.txt.p.vm
│       ├── models/entity.py.e.vm   # Modèle SQLAlchemy par entité
│       ├── schemas/entity.py.e.vm  # Pydantic Create/Update/Read + PageResponse par entité
│       ├── repositories/entity.py.e.vm
│       └── routers/entity.py.e.vm  # APIRouter FastAPI par entité
├── quickstart-conf/
│   ├── 01-create.sql               # Schéma H2 (copie du projet Angular)
│   └── celerio-maven-plugin.xml    # Config Celerio (entités, enums, exclusions)
└── quickstart/
    ├── pom.xml                     # Pipeline Maven 3 profils
    └── app/                        # Code généré (ne pas modifier manuellement)
        ├── main.py
        ├── database.py             # SQLite en dev (app.db)
        ├── models/
        ├── schemas/
        ├── repositories/
        └── routers/
```

## Versions cibles

- **Celerio** : 4.0.24-SNAPSHOT (`/home/herve/celerio/`)
- **Java** : 25 (`/home/herve/jdk-25.0.2+10`) — moteur Celerio uniquement
- **Python** : 3.10+
- **FastAPI** : 0.115+, **SQLAlchemy** : 2.0+, **Pydantic** : 2.0+

## Commandes essentielles

```bash
export JAVA_HOME=/home/herve/jdk-25.0.2+10

# Builder le pack de templates
mvn -f pack-python/pom.xml install

# Recréer DB H2 + extraire metadata + générer les sources Python
mvn -f quickstart/pom.xml -Pdb,metadata,gen generate-sources

# Démarrer l'application (depuis quickstart/)
uvicorn app.main:app --reload --port 8001
# Swagger UI → http://localhost:8001/docs
```

## Convention de templates Velocity

- `.p.vm` : généré une seule fois (ne sera pas écrasé si le fichier existe déjà)
- `.e.vm` : généré pour chaque entité (écrasé à chaque génération)

## API Celerio dans les templates

### Attributs — méthodes prédicats (NE PAS utiliser `$attr.type.name`)
- `$attr.isLocalDate()`, `$attr.isInstant()`, `$attr.isLocalDateTime()`
- `$attr.isBoolean()`, `$attr.isString()`, `$attr.isNumeric()`, `$attr.isBlob()`
- `$attr.isInFk()`, `$attr.isSimplePk()`, `$attr.isEnum()`
- `$attr.type` → String Java (ex: `"Integer"`, `"Long"`, `"BigDecimal"`)
- `$attr.var` → nom de l'attribut camelCase

### Entité
- `$entity.model.type` → nom de la classe (ex: `Author`)
- `$entity.model.var` → variable camelCase (ex: `author`)
- `$entity.model.vars` → pluriel (ex: `authors`)
- `$entity.primaryKey.attributes` → itérable des attributs PK
- `$entity.primaryKey.attributes.get(0).var` → premier attribut PK
- `$entity.nonCpkAttributes.list` → attributs non-CPK (inclut les PK simples !)
- `$entity.xToOne.list` → relations ManyToOne
- `$entity.oneToMany.list` → relations OneToMany (ne pas utiliser en SQLAlchemy → AmbiguousForeignKeysError)

### Relations xToOne
- `$rel.fromAttribute` → attribut FK sur cette entité
- `$rel.fromAttribute.var` → nom de la colonne FK (ex: `holderId`)
- `$rel.fromAttribute.isSimplePk()` → true si relation inverse oneToOne (PK = FK)
- `$rel.toAttribute.var` → colonne référencée côté cible (ex: `holderId` dans Passport)
- `$rel.toEntity.model.type` → classe cible (ex: `Passport`)
- `$rel.to.var` → nom de la relation (ex: `passport`)

## Points d'attention

### Velocity
- `##` supprime le reste de la ligne ET le saut de ligne
- Espaces AVANT `##` sont produits en sortie
- `#macro(name $arg)##...#end##` sur la même ligne → pas de retour à la ligne
- Appel inline : `#macroName($arg)` sans `#` en fin (sinon `Integer#` dans le résultat)
- Pas de `#foreach` avec `$entity.primaryKey.attributes.list` → `attributes` est déjà une List

### SQLAlchemy
- `$entity.nonCpkAttributes.list` inclut les PK simples → filtrer avec `&& !$attr.isSimplePk()`
- Inverse oneToOne (Passport→User) : générer `relationship()` sans colonne FK (c'est la FK de l'autre côté)
- Utiliser `foreign_keys="[TargetClass.fkColumn]"` (string) pour les inverse oneToOne
- Ajouter `overlaps="fkAttrName_rel"` sur les inverse oneToOne pour éviter les SAWarning

### Maven
- `pom.xml` avec `<packaging>pom</packaging>` → sql-maven-plugin saute par défaut → ajouter `<forceMojoExecution>true</forceMojoExecution>`
- Paths config : utiliser `${project.basedir}/../quickstart-conf/...` (pas de chemin relatif nu)
- `$configuration.applicationName` (pas `$project.applicationName`)

### celerio-pack.xml
- `<packDescription2 value=""/>` OBLIGATOIRE (même vide) — sinon NPE dans le moteur Celerio

## Base de données

En développement, l'application utilise SQLite (`quickstart/app.db`). La DB est créée
automatiquement au démarrage via `create_tables()` dans `database.py`.

La DB H2 (profil Maven `db`) est utilisée uniquement pendant la génération pour extraire
les métadonnées de schéma. Elle n'est pas utilisée par l'application Python.
