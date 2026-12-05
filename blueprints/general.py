from flask import Blueprint, render_template, request, redirect, url_for
from models.Product import Product
general = Blueprint("general_blueprint", __name__)

@general.route("/")
def home():
    products = Product.query.filter(Product.active == 1)
    search = request.args.get('search', None)
    if search != None:
        products = products.filter(Product.name.like(f'%{search}%'))
    products = products.all()
    return render_template("general/main.html", products=products, search=search)

@general.route("/product/<int:id>")
def product_shortcut(id):
    product_do = Product.query.filter(Product.id == id).filter(Product.active == 1).first_or_404()
    return redirect(url_for("general_blueprint.product", id=product_do.id, name=product_do.name))

@general.route("/product/<int:id>/<string:name>")
def product(id, name):
    product_do = Product.query.filter(Product.id == id).filter(Product.active == 1).first_or_404()
    if product_do.name != name:
        return redirect(url_for("general_blueprint.product", id=product_do.id, name=product_do.name))
    return render_template("general/product.html", p=product_do)

@general.route("/about")
def about():
    return render_template("general/about.html")