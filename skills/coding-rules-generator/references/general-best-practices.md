# General Best Practices for AI-Followable Code

When generating coding rules, emphasize these core principles to ensure the AI produces high-quality, maintainable code.

## Core Principles

- **SOLID**: Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, Dependency Inversion.
- **DRY (Don't Repeat Yourself)**: Avoid code duplication by abstracting common logic.
- **KISS (Keep It Simple, Stupid)**: Favor simplicity over complex, clever solutions.
- **YAGNI (You Ain't Gonna Need It)**: Do not add functionality until it is necessary.
- **Clean Code**: Meaningful names, small functions, clear intent.

## AI-Specific Guidelines

- **Self-Documenting Code**: Prefer clear naming over comments.
- **Explicit Types**: Always use explicit typing (avoid `any`, `dynamic` where possible).
- **Functional Purity**: Encourage pure functions to make testing and reasoning easier.
- **Error Handling**: Use consistent error handling patterns (e.g., Result objects, custom exceptions).
