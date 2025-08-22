from django.shortcuts import get_object_or_404, render
from books.models import BookCollection

# Create your views here.
def BookmarkLV(request):
	object_list = BookCollection.objects.all()
	context = {'object_list': object_list}
	return render(request, 'books/bookmark_list.html', context)

def BookmarkDV(request, id):
	object = get_object_or_404(BookCollection, pk=id)
	return render(request, 'books/bookmark_detail.html', {'object': object})