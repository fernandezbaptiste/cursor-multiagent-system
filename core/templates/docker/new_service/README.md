# Docker New Service Template

Template para adicionar um novo servico ao Docker Compose.

## Arquivos

```
new_service/
├── docker-compose.service.yml  # Servico para incluir
├── Dockerfile                  # Dockerfile do servico
└── .env.example               # Variaveis de ambiente
```

## Uso

1. Copie o conteudo de `docker-compose.service.yml` para seu `docker-compose.yml`
2. Copie o `Dockerfile` para o diretorio do servico
3. Configure as variaveis de ambiente

## Variaveis a substituir

- `{service}` - Nome do servico (ex: api, worker)
- `{SERVICE}` - Nome em maiusculas (ex: API, WORKER)
- `{port}` - Porta do servico
