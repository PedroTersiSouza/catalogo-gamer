# Catálogo Gamer

Aplicação web em Django para organizar uma coleção pessoal de jogos.

## Stack
- Python
- Django 6
- SQLite
- Django Admin
- HTML/CSS
- JavaScript puro

## Instalação

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

Linux/macOS:
```bash
source .venv/bin/activate
```

Depois:

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Acesse:
- Catálogo: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Regras principais
- Uma Review pertence a um único Game.
- Review só pode existir para jogos com status `COMPLETED`.
- Nota pessoal entre 0.0 e 5.0.
- Data de conclusão não pode ser anterior ao lançamento.
- Plataforma adquirida aparece no Admin somente quando o formato não é `NONE`.

## Testes

```bash
python manage.py test
```
