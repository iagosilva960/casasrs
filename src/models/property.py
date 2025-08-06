from src.models.user import db

class Property(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    address = db.Column(db.String(200), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    state = db.Column(db.String(100), nullable=False)
    zip_code = db.Column(db.String(20), nullable=True)
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), nullable=False)
    property_type = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f'<Property {self.address}>'

