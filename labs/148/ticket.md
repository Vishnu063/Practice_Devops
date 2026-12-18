# INC-148 · Target health diagnosis

Target health shows unhealthy, Target.ResponseCodeMismatch, status 404. The configured path is /ping. A direct GET /ready returns 200. Enter the verified candidate path. Confirm that it reflects readiness before changing anything. Write only the requested answer to `.practice/answer`.

**AWS CLI field exercise**

In your authorized AWS sandbox with the correct profile and region, use this read-only query. For 147 set DB_SG to the database security group ID. For 148 set TARGET_GROUP_ARN to the target group ARN. Compare the real output with the sample locally. Keep account details private. The automatic check grades only the sample. Record live completion separately.

```bash
aws elbv2 describe-target-health --target-group-arn "$TARGET_GROUP_ARN" --query "TargetHealthDescriptions[].TargetHealth"
```

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
