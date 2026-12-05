# stateless-semantic-router

## Docker Model Runner
### Pull embedding model

```bash
docker model pull ai/qwen3-embedding
```

### Generate Embeddings
```bash
curl http://localhost:12434/engines/v1/embeddings \
  -H "Content-Type: application/json" \
  -d '{
    "model": "ai/qwen3-embedding",
    "input": "A dog is an animal"
  }'
```