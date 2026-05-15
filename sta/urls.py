from django.urls import path
from .views import (
    SignupView,
    CreateEntryView,
    EntryListView,
    OtherEntrylistView,
    EntryDetailView,
    EntryUpdateView,
    EntryDeleteView,
    OtherEntryDetailView,
)

urlpatterns = [
    path("signup/", SignupView.as_view(), name="signup"),
    path("", CreateEntryView.as_view(), name="create_entry"),
    path("entries/", EntryListView.as_view(), name="entries"),
    path("other-entries/", OtherEntrylistView.as_view(), name="other_entries"),
    path(
        "entry/entry-detail/<int:pk>/", EntryDetailView.as_view(), name="entry_detail"
    ),
    path(
        "entry/entry-detail/<int:pk>/update",
        EntryUpdateView.as_view(),
        name="entry_detail_update",
    ),
    path(
        "entry/entry-detail/<int:pk>/delete",
        EntryDeleteView.as_view(),
        name="entry_detail_delete",
    ),
    path(
        "entry/other-entry-detail/<int:pk>/",
        OtherEntryDetailView.as_view(),
        name="other_detail",
    ),
]
