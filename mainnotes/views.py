from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .models import Folder, Note

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account was created.')
            return redirect('mainnotes:folder_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def folder_list(request, folder_id=None):
    if folder_id:
        current_folder = get_object_or_404(Folder, id=folder_id, owner=request.user)
        folders = Folder.objects.filter(parent=current_folder, owner=request.user)
        notes = Note.objects.filter(folder=current_folder, owner=request.user)
    else:
        current_folder = None
        folders = Folder.objects.filter(parent=None, owner=request.user)
        notes = Note.objects.filter(folder=None, owner=request.user)

    breadcrumbs = []
    temp = current_folder
    while temp:
        breadcrumbs.insert(0, temp)
        temp = temp.parent

    return render(request, 'mainnotes/folder_list.html', {
        'current_folder': current_folder,
        'folders': folders,
        'notes': notes,
        'breadcrumbs': breadcrumbs,
    })

@login_required
def tree_view(request):
    def build_tree(parent=None):
        folders = Folder.objects.filter(parent=parent, owner=request.user)
        tree = []
        for folder in folders:
            tree.append({
                'folder': folder,
                'children': build_tree(folder),
                'notes': Note.objects.filter(folder=folder, owner=request.user)
            })
        return tree
    tree = build_tree()
    root_notes = Note.objects.filter(folder=None, owner=request.user)

    return render(request, 'mainnotes/tree_view.html', {
        'tree': tree,
        'root_notes': root_notes,
    })

@login_required
def folder_tree(request):
    root_folders = Folder.objects.filter(parent = None, owner=request.user)
    return render(request, 'mainnotes/folder_tree.html', {
        'root_folders': root_folders,
    })

@login_required
def get_folder_tree(user, parent = None):
    folders = Folder.objects.filter(owner=user, parent=parent)
    tree = []
    for folder in folders:
        tree.append({
            'folder': folder,
            'children': get_folder_tree(user, folder),
            'notes': Note.objects.filter(folder=folder, owner=user)
        })
    return tree

@login_required
def folder_create(request, parent_id=None):
    if not parent_id:
        parent_id = request.GET.get('parent')
    if request.method == 'POST':
        name = request.POST.get('name')
        parent = None
        if parent_id:
            parent = get_object_or_404(Folder, id=parent_id, owner=request.user)

        folder = Folder.objects.create(
            name=name,
            parent=parent,
            owner=request.user
        )
        messages.success(request, f'Folder "{name}" was created.')

        if parent:
            return redirect('mainnotes:folder_list', folder_id=parent.id)
        return redirect('mainnotes:folder_list')

    return render(request, 'mainnotes/folder_form.html', {'parent_id': parent_id})

@login_required
def folder_delete(request, folder_id):
    folder = get_object_or_404(Folder, id=folder_id, owner=request.user)
    parent_id = folder.parent.id if folder.parent else None

    if request.method == 'POST':
        folder_name = folder.name
        folder.delete()
        messages.success(request, f'Folder "{folder_name}" was deleted.')

        if parent_id:
            return redirect('mainnotes:folder_list', folder_id=parent_id)
        return redirect('mainnotes:folder_list')

    return render(request, 'mainnotes/folder_confirm_delete.html', {'folder': folder})

@login_required
def note_list(request):
    notes = Note.objects.filter(owner=request.user)
    return render(request, 'mainnotes/note_list.html', {'notes': notes})

@login_required
def note_detail(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)
    return render(request, 'mainnotes/note_detail.html', {'note': note})

@login_required
def note_create(request, folder_id=None):
    if not folder_id:
        folder_id = request.GET.get('folder')
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        folder = None

        if folder_id:
            folder = get_object_or_404(Folder, id=folder_id, owner=request.user)

        note = Note.objects.create(
            title=title,
            content=content,
            owner=request.user,
            folder=folder
        )
        messages.success(request, f'Note "{title}" was created.')

        if folder:
            return redirect('mainnotes:folder_list', folder_id=folder.id)
        return redirect('mainnotes:folder_list')

    return render(request, 'mainnotes/note_form.html', {'folder_id': folder_id})

@login_required
def note_edit(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)

    if request.method == 'POST':
        note.title = request.POST.get('title')
        note.content = request.POST.get('content')
        note.save()
        messages.success(request, f'Note "{note.title}" was updated.')
        return redirect('mainnotes:note_detail', note_id=note.id)

    return render(request, 'mainnotes/note_form.html', {'note': note})

@login_required
def note_delete(request, note_id):
    note = get_object_or_404(Note, id=note_id, owner=request.user)
    folder_id = note.folder.id if note.folder else None

    if request.method == 'POST':
        note_title = note.title
        note.delete()
        messages.success(request, f'Note "{note_title}" was deleted.')

        if folder_id:
            return redirect('mainnotes:folder_list', folder_id=folder_id)
        return redirect('mainnotes:folder_list')

    return render(request, 'mainnotes/note_confirm_delete.html', {'note': note})