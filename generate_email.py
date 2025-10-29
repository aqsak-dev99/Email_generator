import os
from datetime import datetime

# Template file paths
TEMPLATES = {
    "professional": "templates/professional.txt",
    "friendly": "templates/friendly.txt",
    "follow_up": "templates/follow_up.txt"
}

def load_template(name):
    path = TEMPLATES.get(name)
    if not path or not os.path.exists(path):
        print(f"Template '{name}' not found!")
        return None
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def generate_email(template_name, **kwargs):
    print(f"Generating email using '{template_name}' template...\n")
    
    template = load_template(template_name)
    if not template:
        return

    # Auto-fill today's date
    kwargs.setdefault('today', datetime.today().strftime('%B %d, %Y'))

    # Precompute sender_email for the professional template
    if template_name == "professional":
        kwargs['sender_email'] = f"{kwargs['sender'].lower().replace(' ', '.')}@{kwargs['company'].lower().replace(' ', '')}.com"

    try:
        content = template.format(**kwargs)
    except KeyError as e:
        print(f"Missing field: {e}")
        return

    # Save to output folder
    os.makedirs("output", exist_ok=True)
    output_file = "output/generated_email.txt"
    
    with open(output_file, "w", encoding='utf-8') as f:
        f.write(content)
    
    print("Email generated successfully!")
    print(f"Saved to: {output_file}\n")
    print("="*50)
    print(content)
    print("="*50)

if __name__ == "__main__":
    # Example: Change these values to test!
    generate_email(
        template_name="professional",
        recipient="Mr. John Smith",
        sender="Jane Doe",
        company="Acme Corp",
        purpose="discuss the new project timeline"
    )
