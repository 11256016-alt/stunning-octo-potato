from django.http import HttpResponse

def show_identity(request):
    return HttpResponse("""
        <h2>台北商業大學</h2>
        <h3>五專資管科</h3>
        <p>11256016</p>
        <p>洪子琁</p>
    """)
