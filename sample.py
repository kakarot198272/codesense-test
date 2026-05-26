def divide(a, b):
    return a / b


def get_user(user_id):
    user = database.find(user_id)
    return user.name


def process_items(items):
    results = []
    for i in range(len(items)):
        results.append(items[i] * 2)
    return results
