# FastAPI CRUD Complete Template

Template completo para criar um novo recurso CRUD em FastAPI.

## Estrutura

```
crud_complete/
├── router.py          # Endpoints da API
├── schemas.py         # Pydantic schemas
├── models.py          # SQLAlchemy models
├── service.py         # Business logic
├── repository.py      # Database operations
└── tests/
    ├── test_router.py
    └── test_service.py
```

## Uso

1. Copie a pasta para seu projeto
2. Renomeie os arquivos substituindo `{resource}` pelo nome do recurso
3. Ajuste os imports e namespaces
4. Registre o router no `main.py`

## Variaveis a substituir

- `{Resource}` - Nome do recurso em PascalCase (ex: User, Product)
- `{resource}` - Nome do recurso em snake_case (ex: user, product)
- `{resources}` - Nome no plural (ex: users, products)

## Exemplo

Para criar um CRUD de `Product`:

```bash
# Copiar template
cp -r crud_complete/ app/products/

# Renomear e ajustar
sed -i 's/{Resource}/Product/g' app/products/*.py
sed -i 's/{resource}/product/g' app/products/*.py
sed -i 's/{resources}/products/g' app/products/*.py
```
