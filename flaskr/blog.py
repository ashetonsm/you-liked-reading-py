from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort
from .getLiked import main

bp = Blueprint('blog', __name__)

@bp.route('/')
def index():
    posts = main()
    return render_template('base.html')