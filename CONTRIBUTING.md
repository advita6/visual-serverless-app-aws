# Contributing

Thank you for your interest in contributing to this project!

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/visual-serverless-app-aws.git`
3. Create a feature branch: `git checkout -b feature/my-feature`
4. Make your changes
5. Run tests
6. Commit and push
7. Open a Pull Request

## Development Setup

```bash
# Lambda
cd lambda && pip install -r requirements-dev.txt
pytest test_handler.py -v

# CDK TypeScript
cd cdk-typescript && npm install && npm test
```

## Commit Message Convention

This project follows [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <short description>
```

Types: `feat`, `fix`, `docs`, `test`, `ci`, `chore`, `refactor`, `perf`

Examples:
- `feat(lambda): Add pagination support for list users`
- `fix(cloudformation): Fix DynamoDB table deletion policy`
- `docs: Update deployment guide for eu-west-1`

## Pull Request Checklist

- [ ] Tests pass locally
- [ ] New features have tests
- [ ] Documentation updated
- [ ] Commit messages follow convention
- [ ] No secrets or credentials in code

## Code Style

- Python: PEP 8, max line length 120, formatted with `black`
- TypeScript: ESLint with AWS CDK recommended rules
- Terraform: `terraform fmt` applied
- YAML: 2-space indentation

## Reporting Issues

Open an issue with:
- Steps to reproduce
- Expected behavior
- Actual behavior
- Environment (OS, tool versions)
