from flask import (
    Blueprint, flash, g, redirect, render_template, request, url_for
)
from werkzeug.exceptions import abort
from .getLiked import main

bp = Blueprint('home', __name__)

@bp.route('/', methods=['POST'])
def handle_post():
    # result is a list of strings, but it's undefined if you try to read it as result[#]. 
    # Just read it as "for s in result."
    result = main()
    return render_template('result.html', result = result)

@bp.route('/', methods=['GET'])
def handle_get():
    data = ["How much could you have read in the amount of time you spent watching your last 5 liked videos?"]
    return render_template('base.html', data = data, len = len(data))