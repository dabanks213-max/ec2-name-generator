# EC2 Random Name Generator

A Python script that generates random, department-based names for EC2 instances.

## Description

This script prompts the user for their department and how many EC2 instance names they need. It generates unique names using a 3-letter department prefix and a random 3-digit suffix (e.g., `FIN-472`). Access is restricted to approved departments only.

## Approved Departments

- Accounting
- Marketing
- FinOps

## How It Works

1. The user enters their department
2. If the department is not on the approved list, the program exits with an unauthorized message
3. If approved, the user enters how many instance names they need
4. The script generates and prints that many unique names

## Example Output

```
Which department are you in? Accounting, Marketing or FinOps? Marketing
How many EC2 instances do you need names for? 3
MAR-512
MAR-847
MAR-193
```

## Usage

```bash
python EC2_random_name.py
```

## Requirements

- Python 3.x
- No external libraries required

## Real World Application

This script simulates the kind of resource naming conventions used in cloud environments like AWS. It can be extended with:

- **boto3** — to automatically tag or launch real EC2 instances with generated names
- **AWS Systems Manager** — to manage instances using the generated name tags
- **AWS Lambda** — to run the naming logic serverless as part of an automation pipeline
