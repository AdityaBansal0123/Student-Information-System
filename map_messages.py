# map_messages.py
replacements = [
    ("Spring Boot Crud Demo", "build: bootstrap Spring Boot 3.2 project with JPA, MySQL, and Web starters"),
    ("Adding 4 Layers", "feat(core): implement layered MVC architecture (Controller-Service-Repository-Model)"),
    ("create model", "feat(domain): define Student entity with JPA annotations and Lombok boilerplate"),
    ("add repository", "feat(data): implement StudentRepository interface for JpaRepository CRUD operations"),
    ("add service", "feat(service): abstract business logic with StudentService contract and ServiceImpl implementation"),
    ("handle exceptions", "fix(error): implement ResourceNotFoundException for 404 handling on student ID lookups"),
    ("add controller", "feat(api): expose RESTful CRUD endpoints in StudentController with @Valid constraints"),
    ("Add README for Spring Boot CRUD application", "docs: initialize comprehensive README with architectural overview and API contracts"),
    ("Updating Readme file", "docs: document MySQL configuration and build/run Maven commands"),
    ("Output or Showcase", "docs: include Postman and localhost API response documentation")
]

with open('message_fixes.txt', 'w', encoding='utf-8') as f:
    for old, new in replacements:
        f.write(f"{old}==>{new}\n")