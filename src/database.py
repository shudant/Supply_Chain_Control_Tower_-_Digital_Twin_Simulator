from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class ShipmentRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.String(80), nullable=False, index=True)
    shipment_id = db.Column(db.String(80), nullable=False, unique=True)
    supplier = db.Column(db.String(120), default="Supplier A")
    origin = db.Column(db.String(120), default="Origin")
    destination = db.Column(db.String(120), default="Destination")
    shipping_mode = db.Column(db.String(80), default="Standard Class")
    order_date = db.Column(db.Date, nullable=True)
    scheduled_days = db.Column(db.Float, default=5)
    actual_days = db.Column(db.Float, default=5)
    quantity = db.Column(db.Float, default=1)
    shipping_cost = db.Column(db.Float, default=0)
    sales = db.Column(db.Float, default=0)
    profit = db.Column(db.Float, default=0)
    delivered_in_full = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "shipment_id": self.shipment_id,
            "supplier": self.supplier,
            "origin": self.origin,
            "destination": self.destination,
            "shipping_mode": self.shipping_mode,
            "scheduled_days": self.scheduled_days,
            "actual_days": self.actual_days,
            "quantity": self.quantity,
            "shipping_cost": self.shipping_cost,
            "sales": self.sales,
            "profit": self.profit,
            "delivered_in_full": self.delivered_in_full,
            "late": self.actual_days > self.scheduled_days,
        }

def init_db():
    db.create_all()
