from django.http import HttpResponse
from .models import TextRecord

# /add?text=Hello
def add_record(request):
    text = request.GET.get('text', '')
    if text:
        record = TextRecord.objects.create(content=text)
        return HttpResponse(f"Record added: {record.content}")
    return HttpResponse("No text provided")

def show_records(request):
    records = TextRecord.objects.all()
    output = "<h1>All Records:</h1><ul>"
    for record in records:
        output += f"<li>{record.content}</li>"
    output += "</ul>"
    return HttpResponse(output)