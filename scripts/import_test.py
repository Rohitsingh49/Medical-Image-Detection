try:
    from app.main import app
    print('import ok')
except Exception as e:
    print('import error:', e)
