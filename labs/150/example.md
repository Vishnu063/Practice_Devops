Impact: Checkout failed for 12 minutes.
Evidence: Probe logs showed 404 on /missing.
Cause: Release 82 configured a nonexistent readiness path.
Recovery: Rollback restored 200 on /ready.
Prevention: Release team will test probe paths before deployment.
