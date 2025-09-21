from app import app, db, Item

with app.app_context():
    item = Item(name="Test item via manage.py")
    db.session.add(item)
    db.session.commit()
    print("Item added:", item.id, item.name)
    items = Item.query.all()
    for i in items:
        print(i.id, i.name)