from mongoengine import Document, StringField

class Blog(Document):
    title = StringField(required=True)
    content = StringField(required=True)
    author = StringField(required=True)

    meta = {"collection": "blogs"}