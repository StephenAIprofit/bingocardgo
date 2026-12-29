"""Three filled example cards per language, shown on the EN and FR home pages."""

EXAMPLES = {
"fr": [
 ("equilibre", "Une année équilibrée", "#3E5A4C", "#C98E6B", [
  "Courir 5 km", "Lire 12 livres", "Économiser 1 000 €", "Visiter un nouveau pays", "Appeler ma famille chaque semaine",
  "Apprendre 300 mots d'une langue", "Me coucher avant 23 h pendant un mois", "Faire une nouvelle randonnée",
  "Une nouvelle recette chaque semaine", "Désencombrer une pièce", "Essayer la méditation", "Organiser un dîner à la maison",
  "Aller à un concert", "Une semaine sans réseaux sociaux", "Mettre à jour mon CV", "Faire du bénévolat",
  "Regarder un lever de soleil", "Écrire une lettre à mon moi futur", "Faire un pique-nique", "Tester un escape game",
  "Donner 50 objets", "M'offrir une journée en solo", "Apprendre à jouer un morceau", "Fêter les petites victoires"]),
 ("sante", "Santé & bien-être", "#22344D", "#C9A24B", [
  "Courir 5 km", "8 000 pas par jour pendant un mois", "Essayer un cours de yoga", "Boire 1,5 L d'eau par jour",
  "M'étirer chaque matin pendant 30 jours", "Me coucher avant 23 h", "Essayer un nouveau sport", "Faire un bilan de santé",
  "Zéro soda pendant 30 jours", "Faire 30 pompes d'affilée", "Prendre les escaliers pendant un mois", "Nager en mer",
  "Tenir la planche 2 minutes", "Faire 30 km à vélo", "Préparer mes repas pendant 4 semaines", "Une semaine sans sucre ajouté",
  "Méditer 10 minutes par jour", "Tenir un journal pendant 30 jours", "Une soirée spa à la maison", "Une journée sans écran",
  "Marcher sans mon téléphone", "Dormir 8 h pendant une semaine", "Faire une randonnée en montagne", "Réussir une traction"]),
 ("epargne-voyages", "Épargne & voyages", "#8A4B3A", "#C9A24B", [
  "Économiser 1 000 €", "Faire un budget annuel", "Noter mes dépenses pendant un mois", "Résilier les abonnements inutiles",
  "Un week-end sans dépenses", "Ouvrir un livret d'épargne", "Mettre en place un virement automatique", "Revendre 10 objets",
  "Rembourser une dette", "Rien acheter de neuf pendant 30 jours", "Comparer mes assurances", "Épargner pour un voyage",
  "Visiter un nouveau pays", "Partir en road trip un week-end", "Faire un voyage en train", "Dormir dans un lieu insolite",
  "Visiter un parc naturel", "Explorer ma propre ville", "Une journée à la plage", "Aller à un festival",
  "Partir en voyage entre amis", "Faire du camping", "Apprendre 50 mots de la langue locale", "Tester 12 nouveaux restaurants"]),
],
"en": [
 ("balanced", "A balanced year", "#3E5A4C", "#C98E6B", [
  "Run a 5K", "Read 12 books", "Save $1,000", "Visit a new country", "Call family every week",
  "Learn 300 words in a new language", "Bed before 11 pm for a month", "Hike a new trail", "Try a new recipe every week",
  "Declutter one room", "Try meditation", "Host a dinner party", "See a live concert", "A week without social media",
  "Update my resume", "Volunteer", "Watch a sunrise", "Write a letter to future me", "Have a picnic", "Try an escape room",
  "Donate 50 things", "Take a day just for me", "Learn to play one song", "Celebrate small wins"]),
 ("health", "Health & wellness", "#22344D", "#C9A24B", [
  "Run a 5K", "8,000 steps a day for a month", "Try a yoga class", "Drink 2 liters of water a day",
  "Stretch every morning for 30 days", "Bed before 11 pm", "Try a new sport", "Get a yearly checkup", "No soda for 30 days",
  "30 push-ups in a row", "Take the stairs for a month", "Swim in the ocean", "Hold a 2-minute plank", "Bike 20 miles in a day",
  "Meal prep for 4 weeks", "A week with no added sugar", "Meditate 10 minutes a day", "Journal for 30 days",
  "A spa night at home", "A day with no screens", "Walk without my phone", "Sleep 8 hours for a week", "Hike a mountain",
  "Do one pull-up"]),
 ("money-travel", "Money & travel", "#8A4B3A", "#C9A24B", [
  "Save $1,000", "Make a yearly budget", "Track every expense for a month", "Cancel unused subscriptions",
  "A no-spend weekend", "Open a high-yield savings account", "Set up automatic savings", "Sell 10 things I don't use",
  "Pay off one debt", "Buy nothing new for 30 days", "Compare my insurance", "Save for a trip", "Visit a new country",
  "Take a weekend road trip", "Take a train trip", "Stay somewhere unusual", "Visit a national park", "Explore my own city",
  "A day at the beach", "Go to a festival", "Travel with friends", "Go camping", "Learn 50 words of the local language",
  "Try 12 new restaurants"]),
],
}
for _l, _xs in EXAMPLES.items():
    for _x in _xs:
        assert len(_x[4]) == 24 and len(set(_x[4])) == 24, (_l, _x[0], len(_x[4]))
