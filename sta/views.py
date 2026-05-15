from django.shortcuts import render
from django.contrib.auth.forms import UserCreationForm
from django.views import generic
from django.urls import reverse_lazy
from .models import Entry, Category
from .forms import EntryForm, EntryUpdateForm
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


"""
Cette classe permet à un utilisateur de s'inscrire.

1. Elle utilise le formulaire UserCreationForm fourni par Django.
2. Si l'inscription réussit, l'utilisateur est redirigé vers la page de connexion.
3. Le template utilisé est registration/signup.html.
"""


class SignupView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy("login")
    template_name = "registration/signup.html"


"""
Cette classe permet à un utilisateur connecté de créer un journal.

LoginRequiredMixin oblige l'utilisateur à être connecté avant d'accéder à cette page.

1. On précise le modèle Entry.
2. On utilise EntryForm comme formulaire personnalisé.
3. On ajoute les catégories dans le contexte pour les afficher dans le template.
4. Quand le formulaire est valide :
   - on récupère la catégorie choisie,
   - on associe automatiquement le journal à l'utilisateur connecté.
5. Après la création, l'utilisateur est redirigé vers la page create_entry.
"""


class CreateEntryView(LoginRequiredMixin, generic.CreateView):
    model = Entry
    form_class = EntryForm
    template_name = "create_entry.html"

    def get_context_data(self, **kwargs):
        # On récupère le contexte de base fourni par Django.
        context = super().get_context_data(**kwargs)

        # On ajoute toutes les catégories pour pouvoir les afficher dans le template.
        context["categories"] = Category.objects.all()

        return context

    def form_valid(self, form):
        # On récupère l'id de la catégorie envoyée depuis le formulaire HTML.
        category_id = self.request.POST.get("category")

        # Si une catégorie a été choisie, on l'associe au journal.
        if category_id:
            form.instance.category_id = category_id

        # On associe automatiquement le journal à l'utilisateur connecté.
        form.instance.author = self.request.user

        # On laisse Django enregistrer le formulaire normalement.
        return super().form_valid(form)

    def get_success_url(self):
        # Après la création, on redirige l'utilisateur vers la page de création.
        return reverse_lazy("create_entry")


"""
Cette classe affiche la liste des journaux de l'utilisateur connecté.

LoginRequiredMixin oblige l'utilisateur à être connecté.

1. On utilise le modèle Entry.
2. Le template utilisé est entry_list.html.
3. Les journaux seront accessibles dans le template avec le nom "entries".
4. get_queryset permet de filtrer les journaux :
   - on affiche uniquement les journaux créés par l'utilisateur connecté,
   - on les trie du plus récent au plus ancien.
"""


class EntryListView(LoginRequiredMixin, generic.ListView):
    model = Entry
    template_name = "entry_list.html"
    context_object_name = "entries"

    def get_queryset(self):
        # On affiche seulement les journaux de l'utilisateur connecté.
        return Entry.objects.filter(author=self.request.user).order_by("-created_at")


"""
Cette classe affiche le détail d'un journal appartenant à l'utilisateur connecté.

LoginRequiredMixin oblige l'utilisateur à être connecté.
UserPassesTestMixin permet de vérifier si l'utilisateur a le droit de voir ce journal.

1. On utilise le modèle Entry.
2. Le template utilisé est entry_detail.html.
3. L'objet sera accessible dans le template avec le nom "entry".
4. test_func vérifie que le journal appartient bien à l'utilisateur connecté.
"""


class EntryDetailView(LoginRequiredMixin, UserPassesTestMixin, generic.DetailView):
    model = Entry
    template_name = "entry_detail.html"
    context_object_name = "entry"

    def test_func(self):
        # On récupère le journal demandé.
        entry = self.get_object()

        # On autorise l'accès seulement si l'utilisateur connecté est l'auteur.
        return entry.author == self.request.user


"""
Cette classe permet à un utilisateur connecté de modifier son propre journal.

LoginRequiredMixin oblige l'utilisateur à être connecté.
UserPassesTestMixin vérifie que l'utilisateur est bien l'auteur du journal.

1. On utilise le modèle Entry.
2. On utilise EntryUpdateForm comme formulaire de modification.
3. Le template utilisé est entry_detail.html.
4. test_func bloque la modification si l'utilisateur n'est pas l'auteur.
5. Après la modification, l'utilisateur est redirigé vers le détail du journal modifié.
"""


class EntryUpdateView(LoginRequiredMixin, UserPassesTestMixin, generic.UpdateView):
    model = Entry
    form_class = EntryUpdateForm
    template_name = "entry_detail.html"

    def test_func(self):
        # On récupère le journal demandé.
        entry = self.get_object()

        # Seul l'auteur du journal peut le modifier.
        return entry.author == self.request.user

    def get_success_url(self):
        # Après modification, on retourne sur la page détail du journal.
        return reverse_lazy("entry_detail", kwargs={"pk": self.object.pk})


"""
Cette classe permet à un utilisateur connecté de supprimer son propre journal.

LoginRequiredMixin oblige l'utilisateur à être connecté.
UserPassesTestMixin vérifie que l'utilisateur est bien l'auteur du journal.

1. On utilise le modèle Entry.
2. Le template utilisé est entry_detail.html.
3. L'objet sera accessible dans le template avec le nom "entry".
4. test_func empêche un utilisateur de supprimer un journal qui ne lui appartient pas.
5. Après suppression, l'utilisateur est redirigé vers la liste de ses journaux.
"""


class EntryDeleteView(LoginRequiredMixin, UserPassesTestMixin, generic.DeleteView):
    model = Entry
    template_name = "entry_detail.html"
    context_object_name = "entry"

    def test_func(self):
        # On récupère le journal demandé.
        entry = self.get_object()

        # Seul l'auteur du journal peut le supprimer.
        return entry.author == self.request.user

    def get_success_url(self):
        # Après suppression, on retourne vers la liste des journaux de l'utilisateur.
        return reverse_lazy("entries")


"""
Cette classe affiche les journaux des autres utilisateurs.

LoginRequiredMixin oblige l'utilisateur à être connecté.

1. On utilise le modèle Entry.
2. Le template utilisé est entries.html.
3. Les journaux seront accessibles dans le template avec le nom "entries".
4. get_queryset permet d'exclure les journaux de l'utilisateur connecté.
5. On affiche donc uniquement les journaux créés par les autres utilisateurs.
"""


class OtherEntrylistView(LoginRequiredMixin, generic.ListView):
    model = Entry
    template_name = "entries.html"
    context_object_name = "entries"
    paginate_by = 3  # Nombre de journaux par page

    def get_queryset(self):
        # On exclut les journaux créés par l'utilisateur connecté.
        return Entry.objects.exclude(author=self.request.user).order_by("-created_at")


"""
Cette classe affiche le détail d'un journal créé par un autre utilisateur.

LoginRequiredMixin oblige l'utilisateur à être connecté.

1. On utilise le modèle Entry.
2. Le template utilisé est other_entry.html.
3. L'objet sera accessible dans le template avec le nom "entry".
4. Ici, on n'utilise pas UserPassesTestMixin parce que ce sont des journaux publics.
"""


class OtherEntryDetailView(LoginRequiredMixin, generic.DetailView):
    model = Entry
    template_name = "other_entry.html"
    context_object_name = "entry"
