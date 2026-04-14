from utils.decorators import login_required

@some_bp.route('/overview')
@login_required
def overview():
    return render_template("overview.html")