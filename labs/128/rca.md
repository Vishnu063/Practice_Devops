A partially added column made the retry non-idempotent. Use a guarded, transactional backfill and record the schema version.
