from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Note

@login_required
def notes_list(request):
    notes = Note.objects.filter(user=request.user)  # login cheytha aalude notes maathram
    return render(request, "notes_list.html", {"notes": notes})

@login_required
def add_note(request):
    if request.method == "POST":  # form submit cheythal
        title = request.POST["title"]
        content = request.POST["content"]
        Note.objects.create(title=title, content=content, user=request.user)
        return redirect("notes_list")  # save cheythittu list page ilekku povanam
    return render(request, "add_note.html")  # GET request aanenkil form kanikkanam

@login_required
def edit_note(request, id):
    note = get_object_or_404(Note, id=id, user=request.user)  # thante note mathram kittan
    if request.method == "POST":  # update button adichal
        note.title = request.POST["title"]
        note.content = request.POST["content"]
        note.save()
        return redirect("notes_list")
    return render(request, "edit_note.html", {"note": note})  # pazhaya data um aayi form kanikkanam

@login_required
def delete_note(request, id):
    note = get_object_or_404(Note, id=id, user=request.user)  # thante note mathram delete aakan
    note.delete()
    return redirect("notes_list")
# Create your views here.
