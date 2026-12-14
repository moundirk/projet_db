class Article:
    def __init__(self, id_article, nom, prix):
        self.id_article = id_article
        self.nom = nom
        self.prix = prix
        self.proprietaire_id = None
        self.est_vendu = False
