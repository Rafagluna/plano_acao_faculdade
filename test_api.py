import urllib.request
import urllib.error
import json

base = 'http://localhost:8000'
errors = []

print('--- TEST /health ---')
try:
    with urllib.request.urlopen(base + '/health') as r:
        print(r.status, r.read().decode('utf-8'))
except Exception as e:
    errors.append(f'/health {e}')

print('--- TEST POST /demands ---')
new = {
    'title': 'Teste automação',
    'category': 'Teste',
    'description': 'Criado por teste',
    'status': 'pendente',
    'owner': 'Bot',
    'created_at': '2026-04-16',
}
try:
    req = urllib.request.Request(
        base + '/demands',
        data=json.dumps(new).encode('utf-8'),
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    with urllib.request.urlopen(req) as r:
        body = r.read().decode('utf-8')
        print(r.status, body)
        created = json.loads(body)['demand']
        demand_id = created['id']
except Exception as e:
    errors.append(f'POST {e}')
    demand_id = None

print('--- TEST PUT /demands/{id} ---')
if demand_id is not None:
    try:
        upd = {
            'title': 'Teste atualizado',
            'category': 'Teste',
            'description': 'Atualizado por teste',
            'status': 'em andamento',
            'owner': 'Bot',
            'created_at': '2026-04-16',
        }
        req = urllib.request.Request(
            f'{base}/demands/{demand_id}',
            data=json.dumps(upd).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='PUT',
        )
        with urllib.request.urlopen(req) as r:
            body = r.read().decode('utf-8')
            print(r.status, body)
    except Exception as e:
        errors.append(f'PUT {e}')

print('--- TEST GET /demands ---')
try:
    with urllib.request.urlopen(base + '/demands') as r:
        data = json.loads(r.read().decode('utf-8'))
        print(r.status, 'count', len(data.get('demands', [])))
except Exception as e:
    errors.append(f'GET demands {e}')

print('--- TEST GET /summary ---')
try:
    with urllib.request.urlopen(base + '/summary') as r:
        print(r.status, r.read().decode('utf-8'))
except Exception as e:
    errors.append(f'GET summary {e}')

print('--- TEST DELETE /demands/{id} ---')
if demand_id is not None:
    try:
        req = urllib.request.Request(
            f'{base}/demands/{demand_id}',
            method='DELETE',
        )
        with urllib.request.urlopen(req) as r:
            print(r.status, r.read().decode('utf-8'))
    except Exception as e:
        errors.append(f'DELETE {e}')

print('--- TEST GET /demands AFTER DELETE ---')
try:
    with urllib.request.urlopen(base + '/demands') as r:
        data = json.loads(r.read().decode('utf-8'))
        print(r.status, 'count', len(data.get('demands', [])))
except Exception as e:
    errors.append(f'GET demands after delete {e}')

print('--- ERRORS ---')
print(errors)
