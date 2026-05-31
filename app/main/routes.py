# pyrefly: ignore [missing-import]
from flask import render_template, redirect, url_for, flash, request
# pyrefly: ignore [missing-import]
from flask_login import login_required, current_user
from app import db
from app.main import main
from app.main.forms import CatForm, InventoryForm
from app.models import Cat, Inventory

@main.route('/')
@main.route('/index')
@login_required
def index():
    return render_template('main/index.html', title='Ana Sayfa')

@main.route('/add_cat', methods=['GET', 'POST'])
@login_required
def add_cat():
    form = CatForm()
    if form.validate_on_submit():
        cat = Cat(name=form.name.data, age=form.age.data, breed=form.breed.data, owner=current_user)
        db.session.add(cat)
        db.session.commit()
        flash('Yeni kediniz başarıyla eklendi!', 'success')
        return redirect(url_for('main.index'))
    return render_template('main/add_cat.html', title='Kedi Ekle', form=form)

@main.route('/add_inventory', methods=['GET', 'POST'])
@login_required
def add_inventory():
    form = InventoryForm()
    if form.validate_on_submit():
        item = Inventory(
            item_name=form.item_name.data,
            quantity=form.quantity.data,
            item_type=form.item_type.data,
            owner=current_user
        )
        db.session.add(item)
        db.session.commit()
        flash('Yeni stok kalemi başarıyla eklendi!', 'success')
        return redirect(url_for('main.index'))
    return render_template('main/add_inventory.html', title='Stok Ekle', form=form)

@main.route('/delete_cat/<int:cat_id>', methods=['POST'])
@login_required
def delete_cat(cat_id):
    cat = db.session.get(Cat, cat_id)
    if cat is None or cat.owner != current_user:
        flash('Böyle bir kedi bulunamadı veya silme yetkiniz yok.', 'danger')
        return redirect(url_for('main.index'))
    db.session.delete(cat)
    db.session.commit()
    flash(f'{cat.name} adlı kediniz silindi.', 'success')
    return redirect(url_for('main.index'))

@main.route('/edit_cat/<int:cat_id>', methods=['GET', 'POST'])
@login_required
def edit_cat(cat_id):
    cat = db.session.get(Cat, cat_id)
    if cat is None or cat.owner != current_user:
        flash('Böyle bir kedi bulunamadı veya düzenleme yetkiniz yok.', 'danger')
        return redirect(url_for('main.index'))
    form = CatForm()
    if form.validate_on_submit():
        cat.name = form.name.data
        cat.age = form.age.data
        cat.breed = form.breed.data
        db.session.commit()
        flash(f'{cat.name} başarıyla güncellendi.', 'success')
        return redirect(url_for('main.index'))
    elif request.method == 'GET':
        form.name.data = cat.name
        form.age.data = cat.age
        form.breed.data = cat.breed
    return render_template('main/edit_cat.html', title='Kediyi Düzenle', form=form, cat=cat)

@main.route('/delete_inventory/<int:item_id>', methods=['POST'])
@login_required
def delete_inventory(item_id):
    item = db.session.get(Inventory, item_id)
    if item is None or item.owner != current_user:
        flash('Böyle bir stok bulunamadı veya silme yetkiniz yok.', 'danger')
        return redirect(url_for('main.index'))
    db.session.delete(item)
    db.session.commit()
    flash(f'{item.item_name} adlı stok silindi.', 'success')
    return redirect(url_for('main.index'))

@main.route('/edit_inventory/<int:item_id>', methods=['GET', 'POST'])
@login_required
def edit_inventory(item_id):
    item = db.session.get(Inventory, item_id)
    if item is None or item.owner != current_user:
        flash('Böyle bir stok bulunamadı veya düzenleme yetkiniz yok.', 'danger')
        return redirect(url_for('main.index'))
    form = InventoryForm()
    if form.validate_on_submit():
        item.item_name = form.item_name.data
        item.quantity = form.quantity.data
        item.item_type = form.item_type.data
        db.session.commit()
        flash(f'{item.item_name} stok kalemi başarıyla güncellendi.', 'success')
        return redirect(url_for('main.index'))
    elif request.method == 'GET':
        form.item_name.data = item.item_name
        form.quantity.data = item.quantity
        form.item_type.data = item.item_type
    return render_template('main/edit_inventory.html', title='Stok Düzenle', form=form, item=item)

@main.route('/profile')
@login_required
def profile():
    return render_template('main/profile.html', title='Profilim')
