# INC-147 · Database path review

The app uses sg-app. RDS permits TCP 5432 from sg-old only. EC2 egress and routes pass. Enter the required source group and port separated by a space. Write only the requested answer to `.practice/answer`.

**AWS CLI field exercise**

In your authorized AWS sandbox with the correct profile and region, use this read-only query. For 147 set DB_SG to the database security group ID. For 148 set TARGET_GROUP_ARN to the target group ARN. Compare the real output with the sample locally. Keep account details private. The automatic check grades only the sample. Record live completion separately.

```bash
aws ec2 describe-security-groups --group-ids "$DB_SG" --query "SecurityGroups[].IpPermissions"
```

Use `./lab inspect` and `./lab verify` from the project root. Explain what the evidence rules out before your next step.
