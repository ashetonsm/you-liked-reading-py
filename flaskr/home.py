@bp.route('/')
def index():
    data = getLiked()
    return render_template('/base.html', data=data)