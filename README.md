# aws-resource-auditor

├── auditor/
│   ├── __init__.py
│   ├── cli.py            # Entry point, argparse/click logic
│   ├── ec2_scanner.py    # EC2 audit logic
│   ├── ebs_scanner.py    # EBS audit logic
│   ├── s3_scanner.py     # S3 audit logic
│   ├── cost_estimator.py # Cost calculations
│   └── reporter.py       # Output formatting
├── tests/
│   └── __init__.py
├── requirements.txt
└── README.md
