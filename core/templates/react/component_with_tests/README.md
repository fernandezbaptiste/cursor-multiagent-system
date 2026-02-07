# React Component with Tests Template

Template para criar um componente React completo com testes.

## Estrutura

```
component_with_tests/
├── {Component}.tsx        # Componente principal
├── {Component}.test.tsx   # Testes unitarios
├── {Component}.stories.tsx # Storybook (opcional)
├── use{Component}.ts      # Custom hook (se necessario)
└── types.ts               # TypeScript types
```

## Uso

1. Copie os arquivos para seu projeto
2. Renomeie substituindo `{Component}` pelo nome do componente
3. Ajuste imports e props conforme necessidade

## Variaveis a substituir

- `{Component}` - Nome do componente em PascalCase
- `{component}` - Nome em camelCase

## Exemplo

Para criar um componente `ProductCard`:

```bash
# Copiar template
cp -r component_with_tests/ src/components/ProductCard/

# Renomear arquivos
mv {Component}.tsx ProductCard.tsx
mv {Component}.test.tsx ProductCard.test.tsx
```
