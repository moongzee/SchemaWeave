from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
def validate(root=ROOT):
    skill = (root / 'SKILL.md').read_text()
    errors = []
    if not re.match(r'^---\nname: schemaweave\ndescription: .+\n---\n', skill):
        errors.append('invalid expected frontmatter')
    for path in re.findall(r'(?:references|templates|examples|scripts)/[\w.-]+', skill):
        if not (root / path).is_file():
            errors.append(f'missing {path}')
    return errors
if __name__ == '__main__':
    errors = validate()
    print('\n'.join(errors) if errors else 'PASS: package integrity')
    raise SystemExit(bool(errors))
