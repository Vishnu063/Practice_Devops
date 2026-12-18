Example local recovery for role.json

```json
{
  "Allow": [
    "s3:PutObject",
    "kms:GenerateDataKey"
  ],
  "Resource": "finance",
  "SSE": "aws:kms"
}
```
