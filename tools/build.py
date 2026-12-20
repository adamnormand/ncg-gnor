#!/usr/bin/env python3
"""Generate the static Le Groupe GESTNORD Inc. site (fr/ + en/).
Run from the repo root:  python3 tools/build.py
All internal links/assets are relative so the site works at
https://adamnormand.github.io/ncg-gnor/ and at https://gestnord.ca/."""
import os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ("fr", "en")

PAGES = {
    "home": "",
    "divisions": "divisions/",
    "nouvelles": "nouvelles/",
    "carrieres": "carrieres/",
    "contact": "contact/",
    "assist": "assist/",
    "privacy": "politique-de-confidentialite/",
    "landing": "landing/",
    "post-nouveau-site-web": "nouveau-site-web/",
    "post-gestnord": "gestnord/",
}
NAV = ["home", "divisions", "carrieres", "contact"]  # News removed at Adam's request

DIVS = [
    dict(key="ewmc", url="https://ewmc.ca/", logo="ewmc-logo.png", wide="ewmc-logo-wide.png", bg="ewmc-bg.jpg",
         phone="(514) 500-6017", tel="5145006017", email="info@ewmc.ca"),
    dict(key="lesage", url="https://lesagetransport.ca/", logo="lesage-logo.png", wide="lesage-logo-wide.png", bg="lesage-bg.jpg",
         phone="(418) 287-3833", tel="4182873833", email="info@lesagetransport.ca"),
    dict(key="immofer", url="https://immofer.ca/", logo="immofer-logo.png", wide="immofer-logo-wide.png", bg="immofer-bg.jpg",
         phone="(514) 500-6016", tel="5145006016", email="info@immofer.ca"),
]
MAPS = "https://www.google.com/maps/dir//34%20rue%20du%20Camp,%20Fermont,%20Qu%C3%A9bec,%20G0G1J0"
FB = "https://www.facebook.com/gestnord"
LI = "https://www.linkedin.com/company/gestnord/about/"
PORTAL = "https://carrieres.gestnord.ca/jobs/carrieres"
T = {
"fr": dict(
  lang="fr-CA", site="Groupe GESTNORD Inc.",
  nav=dict(home="Entreprise", divisions="Divisions", nouvelles="Nouvelles", carrieres="Carrières", contact="Contact"),
  skip="Aller au contenu", menu="Menu", other_lang="English (Canada)", other_short="EN", this_short="FR",
  divisions_top=[("ewmc", "East to West Mining and Construction Solutions Inc."), ("lesagetransport", "Lesage Transport Ltée"), ("immofer", "Immofer Investissements Inc.")],
  visit="Allez vers le site web",
  join_title="Devenez membre de notre grande famille engagée !",
  join_text="Consultez la page de carrière pour en apprendre davantage ou pour postuler",
  join_btn="Allez à la page Carrières",
  recent="Nouvelles récentes",
  about_title="À propos de nous",
  about=[
    "Bienvenue chez Le Groupe GESTNORD Inc., une société de portefeuille diversifiée basée à Fermont et qui sert quelques industries complémentaires dans le nord du Québec, de l'Ontario et du Nunavut.",
    "Comme un employeur de choix et compététif, plus de 150 indivus sont des fiers membres de notre équipe toujours en croissance.",
    "Les membres de notre équipe sont des employés de la compagnie parent, GESTNORD, et sont appelés à répondent aux besoins des différents entreprises dans notre portefeuille.",
    "Notre engagement à stimuler la croissance et l'excellence dans quelques industries définit qui nous sommes et ce que nous faisons. Avec une base solide construite sur des années d'expérience et une vision tournée vers l'avenir, nous sommes fiers de notre capacité à nous adapter au paysage de marché en constante évolution tout en maintenant les valeurs fondamentales qui sous-tendent notre succès.",
    "Alors que nous continuons à croître, nous restons attachés à contribuer au tissu économique et social de notre communauté, en favorisant un environnement où les entreprises et les personnes peuvent prospérer.",
  ],
  contact_us="Pour nous joindre",
  our_divisions="Nos Divisions",
  div_home={
    "ewmc": "East to West Mining fournit des services d’entretien mécanique à l’industrie minière au Canada, offrant des services complémentaires, notamment la distribution de pièces, les inspections et les diagnostics avancés.",
    "lesage": "Lesage Transport offre de services variés, incluant la location de machinerie lourde avec opérateur, l'entretien de routes, le déneigement résidentiel et commercial, ainsi que la production et la distribution de produits granulaires comme le gravier et le sable. Notre flotte moderne et notre approche axée sur le client garantissent une livraison sûre et rapide des marchandises, favorisant de solides relations avec nos clients et soutenant les marchés locaux et plus larges.",
    "immofer": "Immofer Investissements Inc. est la divsion de développement immobilier et de gestion des immobilisations d'hébergement des employés de notre groupe et ses fililales. Les services de gestion incluent la coordination de les réservations, l'entretien ménager, les télécommunications, la sécurité, les réparations et autres considérations pour assurer le bien-être de nos employés hors de leurs cadres de travail.",
  },
  div_names={"ewmc": "East to West Mining and Construction Solutions Inc.", "lesage": "Lesage Transport Ltée", "immofer": "Immofer Investissements Inc."},
  more_divisions="En savoir plus sur nos divisions",
  social_title="Réseaux sociaux",
  social_text="Restez connecté avec Le Groupe GESTNORD Inc. grâce à nos canaux de médias sociaux. Suivez-nous pour obtenir les dernières mises à jour sur nos projets, les actualités de l'entreprise et des informations sur l'industrie. Nous attachons de l'importance à l'interaction avec notre communauté et nos parties prenantes, et nos plateformes sociales sont l'endroit idéal pour entamer une conversation, partager des idées et rester informé de nos initiatives en cours.",
  cta_title="Joignez-vous à l'équipe",
  cta_text="Consultez les affichages courants et postulez !",
  cta_btn="Allez vers la page Carrières",
  footer_about="Le Groupe GESTNORD Inc. est une société de portefeuille diversifiée basée à Fermont et qui sert quelques industries complémentaires dans le nord du Québec, de l’Ontario et du Nunavut.",
  coords="Coordonnées", contact="Contact", nos_divisions="Nos divisions",
  footer_divs=["Le Groupe GESTNORD", "East to West Mining Solutions", "Lesage Transport", "Immofer Investissements"],
  rights="© Le Groupe GESTNORD Inc.", all_rights="Tous droits réservés.", privacy="Politique de confidentialité",
  home_crumb="Accueil",
  div_intro="Chez Groupe GESTNORD, nous supervisons et soutenons un portefeuille d'entreprises dynamiques, chacune excellant dans son marché respectif. Notre approche est pratique et collaborative, garantissant que chaque entreprise sous notre groupe non seulement respecte, mais dépasse les normes de l'industrie.",
  div_tabs=[("ewmc", "East to West Mining"), ("lesagetransport", "Lesage Transport"), ("immofer", "Immofer Investissements")],
  div_body={
    "ewmc": [
      "Depuis 2015, EWMC fournit des services d'entretien mécanique à l'industrie minière au Canada, avec des services complémentaires tels que la distribution de pièces, les inspections, les diagnostics avancés et l'assistance routière.",
      "Notre proposition de valeur est simple : un travail exceptionnel accompli par du personnel qualifié, certifié et/ou expérimenté, incluant des mécaniciens, soudeurs et ouvriers.",
      "Notre service de qualité est dû à notre main-d'œuvre qualifiée, notre système de gestion de la qualité, un temps de réponse très compétitif, ainsi qu'à l'étendue des services complémentaires tels que l'approvisionnement et la distribution de pièces, les diagnostics de systèmes avancés, l'assistance routière, les mandats d'inspection gouvernementale pour les véhicules lourds, et bien plus encore."],
    "lesage": [
      "Lesage Transport propose une gamme de services variés tels que la location de matériel lourd avec opérateur, l'entretien et la construction de routes, le déneigement résidentiel et commercial et la production et la distribution de produits granulaires tels que le gravier et le sable.",
      "Lesage est une entreprise de renom dans la région, car elle est présente depuis bien avant la fondation de la ville de Fermont.",
      "Nous sommes très fiers de notre histoire, de notre contribution continue et de l'importance que nous représentons pour la région depuis des décennies."],
    "immofer": [
      "Immofer Investments Inc. est la divsion de développement immobilier et de gestion des immobilisations d'hébergement des employés de notre groupe et ses fililales.",
      "Les services de gestion incluent la coordination de les réservations, l'entretien ménager, les télécommunications, la sécurité, les réparations et autres considérations pour assurer le bien-être de nos employés hors de leurs cadres de travail."],
  },
  website="Site web", call="Téléphoner",
  div_addr="34, rue du Camp, Fermont (Québec) G0G 1J0",
  read_more="Lire la suite", back_list="Retour aux nouvelles", newer="Plus récent", older="Plus ancien", by="Publié par",
  posts={
    "post-nouveau-site-web": dict(title="GESTNORD : Nouveau Site Web", day="24", mon="Mai", date="24 mai 2024", iso="2024-05-24", img="news-nouveau-site-web.jpg",
      excerpt="Le Groupe GESTNORD est heureux d'annoncer avec enthousiasme le lancement de son tout nouveau site Web…",
      body=["Le Groupe GESTNORD est heureux d’annoncer avec enthousiasme le lancement de son tout nouveau site Web, marquant ainsi une nouvelle ère dans notre engagement envers nos clients et partenaires. Conçues avec soin et dévouement, les nouvelles plateformes en ligne de chacune de nos sociétés offrent une expérience utilisateur améliorée et une navigation intuitive, reflétant notre engagement envers l’excellence et l’innovation. Grâce à ces nouveaux sites Web, nos clients auront un accès facile à une gamme complète de produits, services et informations pertinents, renforçant ainsi notre position en tant que leader dans notre domaine. Nous sommes impatients de continuer à servir nos clients avec le plus haut niveau de qualité et d’engagement, et nous sommes convaincus que ces nouvelles initiatives renforceront encore davantage notre relation avec notre précieuse clientèle."]),
    "post-gestnord": dict(title="GESTNORD : L’expansion vers l’avenir", day="01", mon="Avr", date="1 avril 2023", iso="2023-04-01", img="news-expansion.jpg",
      excerpt="GESTNORD : une nouvelle entité formée par l'association de trois entreprises locales majeures…",
      lead="GESTNORD : une nouvelle entité formée par l’association de trois entreprises locales majeures",
      body=[
        "Groupe GESTNORD voit le jour avec l’aquisition de Lesage Transport Ltée par les mêmes actionnaires de East to West Mining and Construction Solutions Inc., ainsi que la création de Immofer Investissements Inc. – maintenant trois entreprises majeures de la région. Cette alliance vise à renforcer les capacités et à offrir une gamme élargie de services dans les secteurs de la maintenance mécanique, la construction, du transport, de l’entretien routière, le déneigement et la production et distribution de produits granulaires, ainsi que de l’investissement immobilier.",
        "La création du Groupe GESTNORD permettra une intégration plus fluide des opérations, offrant ainsi à nos clients une expérience plus cohérente et efficace. En regroupant nos ressources et notre expertise, nous sommes convaincus de pouvoir mieux répondre aux besoins de nos clients tout en maintenant des normes élevées de qualité et de service.",
        "Nous sommes également heureux d’accueillir Dominic Morin au sein du Groupe GESTNORD, qui a acquis des actions de la société auprès de Simon Fortin. Cette nouvelle participation renforce notre positionnement sur le marché et témoigne de la confiance des investisseurs dans notre vision et nos capacités.",
        "GESTNORD est résolument engagé à poursuivre son engagement envers ses clients et ses partenaires, en offrant des solutions innovantes et efficaces dans tous les aspects de nos activités. Nous sommes impatients de cette nouvelle étape de notre croissance et nous nous réjouissons de continuer à servir notre communauté avec dévouement et intégrité.",
        "Pour plus d’informations sur GESTNORD, veuillez visiter notre site web ou nous contacter directement."]),
  },
  car_tabs=[("pourquoi", "Pourquoi GESTNORD?"), ("affichages", "Postes affichés")],
  car_title="Devenez membre de l'équipe !",
  car_intro="Chez GESTNORD Investments, nous croyons que nos employés sont notre plus grand atout. En tant qu'employeur, nous nous efforçons de créer un environnement où le talent est valorisé, la créativité encouragée, et la croissance professionnelle est primordiale. Voici ce que vous pouvez attendre lorsque vous rejoignez notre équipe:",
  car_portal_text="Allez sur notre portail de recrutement pour postuler ou simplement voir les affichages courants",
  car_portal_btn="Accédez au portail maintenant",
  car_why="Pourquoi nous choisir ?",
  car_reasons=[
    ("Engagement envers l'excellence", "Rejoignez une équipe qui fixe des normes élevées et cherche constamment à s'améliorer. L'excellence est au cœur de notre culture, que vous travailliez sur des projets, collaboriez avec des collègues ou interagissiez avec des clients."),
    ("Environnement de travail favorable", "Travaillez aux côtés de professionnels talentueux dans un environnement propice à la collaboration et à l'esprit d'équipe. Notre culture inclusive encourage la communication ouverte et le partage d'idées."),
    ("Rémunération competétif", "Rejoindre notre entreprise, c'est bénéficier d'une rémunération compétitive accompagnée d'un plan de pension attrayant. Nous offrons une assurance collective pour vous et votre famille, ainsi que des horaires de travail flexibles pour mieux concilier vie professionnelle et personnelle. Vous profiterez également d'une pension alimentaire et d'un salaire compétitif, en plus de nombreux autres avantages."),
    ("Équilibre vie professionnelle/vie privée", "Nous priorisons votre bien-être tout en atteignant les objectifs commerciaux. Profitez d'un environnement de soutien qui vous aide à équilibrer efficacement votre vie personnelle et professionnelle."),
    ("Travail impactant", "Faites une différence significative en impulsant le succès de l'entreprise et en impactant les industries. Que ce soit dans la prise de décisions stratégiques ou les activités opérationnelles, votre travail est important."),
    ("Opportunités d'avancement", "Développez votre carrière avec des opportunités de promotion et de reconnaissance du travail acharné. La mobilité interne vous permet de relever de nouveaux défis et d'étendre vos responsabilités."),
  ],
  car_family="Rejoignez la Famille !",
  car_family_text="Rejoignez-nous chez GESTNORD Investissements et faites partie d'une équipe dynamique qui façonne l'avenir de plusieurs industries. Nous sommes toujours à la recherche de personnes talentueuses partageant notre passion pour l'excellence, l'innovation et la croissance. Découvrez nos opportunités d'emploi actuelles et franchissez la prochaine étape de votre carrière avec nous. Nous sommes impatients de vous accueillir dans notre équipe!",
  car_posted="Postes actuellement affichés",
  car_posted_text="Consultez tous les postes actuellement affichés et postulez en ligne sur notre portail de recrutement.",
  car_posted_btn="Voir les postes affichés",
  contact_intro=[
    "Nous valorisons la communication ouverte et sommes là pour vous aider avec toutes les demandes ou informations dont vous pourriez avoir besoin.",
    "Que vous soyez un client potentiel, un partenaire, un investisseur ou simplement intéressé à en savoir plus sur les investissements GESTNORD et notre portefeuille d'entreprises, nous sommes prêts à vous connecter.",
    "Nous vous invitons à contacter notre siège social pour toute information concernant nos divisions."],
  hq="Siège social",
  hq_sub="Découvrez nos services et ce que nous pouvons faire pour vous !",
  write_us="Écrivez-nous", write_btn="Envoyer un courriel", write_text="Écrivez-nous par courriel et nous vous répondrons dans les plus brefs délais.",
  our_social="Nos réseaux sociaux",
  contact_social=[
    "Restez connecté avec les investissements GESTNORD grâce à nos réseaux sociaux.",
    "Suivez-nous pour les dernières mises à jour sur nos projets, les actualités de l'entreprise et les idées liées à l'industrie.",
    "La communication avec notre communauté et nos parties prenantes est très importante pour nous, et nos plateformes de médias sociaux sont des lieux de conversation idéaux pour participer, partager des idées et rester informé de nos initiatives en cours.",
    "Rejoignez-nous en ligne pour avoir un aperçu des coulisses de notre travail et pour participer à des discussions sur les tendances et les innovations de l'industrie.",
    "@GESTNORD sur toutes les plateformes."],
  directions="Itinéraire",
  assist_title="Assistance à distance",
  assist_text="Pour obtenir de l'assistance technique à distance, veuillez communiquer avec notre équipe, qui vous fournira le lien de connexion sécurisé Zoho Assist.",
  assist_btn="Demander de l'assistance",
  landing_title="Le Groupe GESTNORD Inc.",
  landing_enter="Entrer sur le site",
),
"en": dict(
  lang="en-CA", site="Groupe GESTNORD Inc.",
  nav=dict(home="Company", divisions="Divisions", nouvelles="News", carrieres="Careers", contact="Contact"),
  skip="Skip to content", menu="Menu", other_lang="Français", other_short="FR", this_short="EN",
  divisions_top=[("ewmc", "East to West Mining and Construction Solutions Inc."), ("lesagetransport", "Lesage Transport Ltée"), ("immofer", "Immofer Investissements Inc.")],
  visit="Go to website",
  join_title="Become a member of our big, committed family!",
  join_text="Visit the careers page to learn more or to apply",
  join_btn="Go to the Careers page",
  recent="Most Recent News",
  about_title="About us",
  about=[
    "Welcome to Le Groupe GESTNORD Inc., a diversified holding company based in Fermont that serves several complementary industries in northern Quebec, Ontario and Nunavut.",
    "As a competitive employer of choice, more than 150 individuals are proud members of our ever-growing team.",
    "Our team members are employees of the parent company, GESTNORD, and are called upon to meet the needs of the various companies in our portfolio.",
    "Our commitment to driving growth and excellence in several industries defines who we are and what we do. With a solid foundation built on years of experience and a forward-looking vision, we are proud of our ability to adapt to the constantly evolving market landscape while maintaining the core values that underpin our success.",
    "As we continue to grow, we remain committed to contributing to the economic and social fabric of our community, fostering an environment where businesses and people can thrive.",
  ],
  contact_us="Contact us",
  our_divisions="Our Divisions",
  div_home={
    "ewmc": "East to West Mining provides mechanical maintenance services to the mining industry in Canada, offering complementary services including parts distribution, inspections and advanced diagnostics.",
    "lesage": "Lesage Transport offers a variety of services, including heavy machinery rental with operator, road maintenance, residential and commercial snow removal, as well as the production and distribution of granular products such as gravel and sand. Our modern fleet and customer-focused approach ensure safe and timely delivery of goods, fostering strong relationships with our customers and supporting local and broader markets.",
    "immofer": "Immofer Investissements Inc. is the real estate development and employee housing asset management division of our group and its subsidiaries. Management services include coordinating reservations, housekeeping, telecommunications, security, repairs and other considerations to ensure the well-being of our employees outside of their work environment.",
  },
  div_names={"ewmc": "East to West Mining and Construction Solutions Inc.", "lesage": "Lesage Transport Ltée", "immofer": "Immofer Investissements Inc."},
  more_divisions="Learn more about our divisions",
  social_title="Social media",
  social_text="Stay connected with Le Groupe GESTNORD Inc. through our social media channels. Follow us for the latest updates on our projects, company news and industry insights. We value interaction with our community and stakeholders, and our social platforms are the ideal place to start a conversation, share ideas and stay informed about our ongoing initiatives.",
  cta_title="Join the team",
  cta_text="Check current openings and apply!",
  cta_btn="Go to the Careers page",
  footer_about="Le Groupe GESTNORD Inc. is a diversified holding company based in Fermont that serves several complementary industries in northern Quebec, Ontario and Nunavut.",
  coords="Contact details", contact="Contact", nos_divisions="Our divisions",
  footer_divs=["Le Groupe GESTNORD", "East to West Mining Solutions", "Lesage Transport", "Immofer Investissements"],
  rights="© Le Groupe GESTNORD Inc.", all_rights="All rights reserved.", privacy="Privacy policy",
  home_crumb="Home",
  div_intro="At Groupe GESTNORD, we oversee and support a portfolio of dynamic companies, each excelling in its respective market. Our approach is hands-on and collaborative, ensuring that every company within our group not only meets, but exceeds industry standards.",
  div_tabs=[("ewmc", "East to West Mining"), ("lesagetransport", "Lesage Transport"), ("immofer", "Immofer Investissements")],
  div_body={
    "ewmc": [
      "Since 2015, EWMC has provided mechanical maintenance services to the mining industry in Canada, with complementary services such as parts distribution, inspections, advanced diagnostics and roadside assistance.",
      "Our value proposition is simple: exceptional work performed by qualified, certified and/or experienced personnel, including mechanics, welders and labourers.",
      "Our quality service is due to our skilled workforce, our quality management system, a very competitive response time, as well as the range of complementary services such as parts procurement and distribution, advanced system diagnostics, roadside assistance, government inspection mandates for heavy vehicles, and much more."],
    "lesage": [
      "Lesage Transport offers a varied range of services such as heavy equipment rental with operator, road maintenance and construction, residential and commercial snow removal, and the production and distribution of granular products such as gravel and sand.",
      "Lesage is a renowned company in the region, as it has been present since well before the founding of the town of Fermont.",
      "We are very proud of our history, our ongoing contribution and the importance we have represented for the region for decades."],
    "immofer": [
      "Immofer Investments Inc. is the real estate development and employee housing asset management division of our group and its subsidiaries.",
      "Management services include coordinating reservations, housekeeping, telecommunications, security, repairs and other considerations to ensure the well-being of our employees outside of their work environment."],
  },
  website="Website", call="Call",
  div_addr="34, rue du Camp, Fermont (Québec) G0G 1J0",
  read_more="Read more", back_list="Back to news", newer="Newer", older="Older", by="Posted by",
  posts={
    "post-nouveau-site-web": dict(title="GESTNORD: New Website", day="24", mon="May", date="May 24, 2024", iso="2024-05-24", img="news-nouveau-site-web.jpg",
      excerpt="Le Groupe GESTNORD is thrilled to announce the launch of its brand-new website…",
      body=["Le Groupe GESTNORD is thrilled to announce the launch of its brand-new website, marking a new era in our commitment to our customers and partners. Carefully and diligently designed, the new online platforms of each of our companies offer an improved user experience and intuitive navigation, reflecting our commitment to excellence and innovation. Through these new websites, our customers will have easy access to a full range of relevant products, services and information, further strengthening our position as a leader in our field. We look forward to continuing to serve our customers with the highest level of quality and commitment, and we are confident that these new initiatives will further strengthen our relationship with our valued clientele."]),
    "post-gestnord": dict(title="GESTNORD: Expanding Toward the Future", day="01", mon="Apr", date="April 1, 2023", iso="2023-04-01", img="news-expansion.jpg",
      excerpt="GESTNORD: a new entity formed by the association of three major local companies…",
      lead="GESTNORD: a new entity formed by the association of three major local companies",
      body=[
        "Groupe GESTNORD came into being with the acquisition of Lesage Transport Ltée by the same shareholders as East to West Mining and Construction Solutions Inc., along with the creation of Immofer Investissements Inc. – now three major companies in the region. This alliance aims to strengthen capabilities and offer a broader range of services in the fields of mechanical maintenance, construction, transportation, road maintenance, snow removal and the production and distribution of granular products, as well as real estate investment.",
        "The creation of Groupe GESTNORD will allow for smoother integration of operations, offering our customers a more consistent and efficient experience. By pooling our resources and expertise, we are confident that we can better meet our customers' needs while maintaining high standards of quality and service.",
        "We are also pleased to welcome Dominic Morin to Groupe GESTNORD, who acquired shares in the company from Simon Fortin. This new participation strengthens our market position and reflects investors' confidence in our vision and capabilities.",
        "GESTNORD is firmly committed to pursuing its commitment to its customers and partners by offering innovative and effective solutions in all aspects of our activities. We look forward to this new stage of our growth and to continuing to serve our community with dedication and integrity.",
        "For more information about GESTNORD, please visit our website or contact us directly."]),
  },
  car_tabs=[("pourquoi", "Why GESTNORD?"), ("affichages", "Job openings")],
  car_title="Become a member of the team!",
  car_intro="At GESTNORD Investments, we believe our employees are our greatest asset. As an employer, we strive to create an environment where talent is valued, creativity is encouraged, and professional growth is paramount. Here is what you can expect when you join our team:",
  car_portal_text="Go to our recruitment portal to apply or simply view current openings",
  car_portal_btn="Access the portal now",
  car_why="Why Choose Us?",
  car_reasons=[
    ("Commitment to excellence", "Join a team that sets high standards and constantly seeks to improve. Excellence is at the heart of our culture, whether you are working on projects, collaborating with colleagues or interacting with customers."),
    ("Supportive work environment", "Work alongside talented professionals in an environment conducive to collaboration and team spirit. Our inclusive culture encourages open communication and the sharing of ideas."),
    ("Competitive compensation", "Joining our company means benefiting from competitive compensation along with an attractive pension plan. We offer group insurance for you and your family, as well as flexible work schedules to better balance work and personal life. You will also enjoy many other benefits."),
    ("Work/life balance", "We prioritize your well-being while achieving business objectives. Enjoy a supportive environment that helps you effectively balance your personal and professional life."),
    ("Impactful work", "Make a significant difference by driving the company's success and impacting industries. Whether in strategic decision-making or operational activities, your work matters."),
    ("Advancement opportunities", "Develop your career with opportunities for promotion and recognition of hard work. Internal mobility allows you to take on new challenges and expand your responsibilities."),
  ],
  car_family="Join the Family!",
  car_family_text="Join us at GESTNORD Investissements and be part of a dynamic team shaping the future of several industries. We are always looking for talented people who share our passion for excellence, innovation and growth. Discover our current job opportunities and take the next step in your career with us. We look forward to welcoming you to our team!",
  car_posted="Currently posted positions",
  car_posted_text="View all currently posted positions and apply online on our recruitment portal.",
  car_posted_btn="View posted positions",
  contact_intro=[
    "We value open communication and are here to help with any requests or information you may need.",
    "Whether you are a potential customer, a partner, an investor or simply interested in learning more about GESTNORD investments and our portfolio of companies, we are ready to connect.",
    "We invite you to contact our head office for any information about our divisions."],
  hq="Head office",
  hq_sub="Discover our services and what we can do for you!",
  write_us="Write to us", write_btn="Send an email", write_text="Send us an email and we will get back to you as soon as possible.",
  our_social="Our social media",
  contact_social=[
    "Stay connected with GESTNORD investments through our social media.",
    "Follow us for the latest updates on our projects, company news and industry-related insights.",
    "Communication with our community and stakeholders is very important to us, and our social media platforms are ideal places for conversation, sharing ideas and staying informed about our ongoing initiatives.",
    "Join us online for a behind-the-scenes look at our work and to take part in discussions on industry trends and innovations.",
    "@GESTNORD on all platforms."],
  directions="Directions",
  assist_title="Remote assistance",
  assist_text="For remote technical assistance, please contact our team, who will provide you with the secure Zoho Assist connection link.",
  assist_btn="Request assistance",
  landing_title="Le Groupe GESTNORD Inc.",
  landing_enter="Enter the site",
),
}
PRIVACY = {
"fr": [
 ("Qui sommes-nous", ["Notre adresse de site Web est : http://gestnord.ca."]),
 ("Commentaires", ["Lorsque les visiteurs laissent des commentaires sur le site, nous collectons les données affichées dans le formulaire de commentaires, en plus de l’adresse IP et de la chaîne d’agent utilisateur du navigateur du visiteur pour aider à la détection du spam.",
   "Une chaîne anonymisée créée à partir de votre adresse e-mail (également appelée hachage) peut être fournie au service Gravatar pour voir si vous l’utilisez. La politique de confidentialité du service Gravatar est disponible ici : https://automattic.com/privacy/. Après l’approbation de votre commentaire, votre photo de profil est visible par le public dans le contexte de votre commentaire."]),
 ("Médias", ["Si vous téléchargez des images sur le site Web, vous devriez éviter de télécharger des images avec des données de localisation intégrées (EXIF GPS). Les visiteurs du site Web peuvent télécharger et extraire toutes les données de localisation des images présentes sur le site Web."]),
 ("Cookies", ["Si vous laissez un commentaire sur notre site, vous pouvez opter pour l’enregistrement de votre nom, adresse e-mail et site Web dans des cookies. Ceux-ci sont pour votre commodité afin que vous n’ayez pas à remplir vos coordonnées à nouveau lorsque vous laissez un autre commentaire. Ces cookies dureront un an.",
   "Si vous visitez notre page de connexion, nous placerons un cookie temporaire pour déterminer si votre navigateur accepte les cookies. Ce cookie ne contient aucune donnée personnelle et est supprimé lorsque vous fermez votre navigateur.",
   "Lorsque vous vous connectez, nous sauvegardons également plusieurs cookies pour enregistrer vos informations de connexion et vos choix d’affichage d’écran. Les cookies de connexion durent deux jours et les cookies d’options d’écran durent un an. Si vous sélectionnez « Se souvenir de moi », votre connexion persistera pendant deux semaines. Si vous vous déconnectez de votre compte, les cookies de connexion seront supprimés.",
   "Si vous modifiez ou publiez un article, un cookie supplémentaire sera enregistré dans votre navigateur. Ce cookie ne contient aucune donnée personnelle et indique simplement l’ID du message de l’article que vous venez de modifier. Il expire après 1 jour."]),
 ("Contenu embarqué depuis d’autres sites", ["Les articles sur ce site peuvent inclure du contenu intégré (par exemple des vidéos, des images, des articles, etc.). Le contenu intégré depuis d’autres sites se comporte de la même manière que si le visiteur avait visité l’autre site Web.",
   "Ces sites Web peuvent collecter des données sur vous, utiliser des cookies, intégrer un suivi tiers supplémentaire et surveiller votre interaction avec ce contenu intégré, y compris le suivi de votre interaction avec le contenu intégré si vous avez un compte et que vous êtes connecté à ce site Web."]),
 ("À qui nous partageons vos données", ["Si vous demandez une réinitialisation de mot de passe, votre adresse IP sera incluse dans l’e-mail de réinitialisation."]),
 ("Combien de temps nous conservons vos données", ["Si vous laissez un commentaire, le commentaire et ses métadonnées sont conservés indéfiniment. Cela permet de reconnaître et d’approuver automatiquement tout commentaire de suivi au lieu de les conserver dans une file d’attente de modération.",
   "Pour les utilisateurs qui s’inscrivent sur notre site Web (le cas échéant), nous stockons également les informations personnelles qu’ils fournissent dans leur profil utilisateur. Tous les utilisateurs peuvent voir, modifier ou supprimer leurs informations personnelles à tout moment (à l’exception de leur nom d’utilisateur). Les administrateurs du site Web peuvent également voir et modifier ces informations."]),
 ("Quels sont vos droits sur vos données", ["Si vous avez un compte sur ce site ou si vous avez laissé des commentaires, vous pouvez demander à recevoir un fichier exporté des données personnelles que nous détenons à votre sujet, y compris toutes les données que vous nous avez fournies. Vous pouvez également demander que nous effacions toutes les données personnelles que nous détenons à votre sujet. Cela ne comprend pas les données que nous sommes obligés de conserver à des fins administratives, légales ou de sécurité."]),
 ("Où sont envoyées vos données", ["Les commentaires des visiteurs peuvent être vérifiés via un service de détection automatique de spam."]),
],
"en": [
 ("Who we are", ["Our website address is: http://gestnord.ca."]),
 ("Comments", ["When visitors leave comments on the site we collect the data shown in the comments form, and also the visitor’s IP address and browser user agent string to help spam detection.",
   "An anonymized string created from your email address (also called a hash) may be provided to the Gravatar service to see if you are using it. The Gravatar service privacy policy is available here: https://automattic.com/privacy/. After approval of your comment, your profile picture is visible to the public in the context of your comment."]),
 ("Media", ["If you upload images to the website, you should avoid uploading images with embedded location data (EXIF GPS) included. Visitors to the website can download and extract any location data from images on the website."]),
 ("Cookies", ["If you leave a comment on our site you may opt-in to saving your name, email address and website in cookies. These are for your convenience so that you do not have to fill in your details again when you leave another comment. These cookies will last for one year.",
   "If you visit our login page, we will set a temporary cookie to determine if your browser accepts cookies. This cookie contains no personal data and is discarded when you close your browser.",
   "When you log in, we will also set up several cookies to save your login information and your screen display choices. Login cookies last for two days, and screen options cookies last for a year. If you select “Remember Me”, your login will persist for two weeks. If you log out of your account, the login cookies will be removed.",
   "If you edit or publish an article, an additional cookie will be saved in your browser. This cookie includes no personal data and simply indicates the post ID of the article you just edited. It expires after 1 day."]),
 ("Embedded content from other websites", ["Articles on this site may include embedded content (e.g. videos, images, articles, etc.). Embedded content from other websites behaves in the exact same way as if the visitor has visited the other website.",
   "These websites may collect data about you, use cookies, embed additional third-party tracking, and monitor your interaction with that embedded content, including tracking your interaction with the embedded content if you have an account and are logged in to that website."]),
 ("Who we share your data with", ["If you request a password reset, your IP address will be included in the reset email."]),
 ("How long we retain your data", ["If you leave a comment, the comment and its metadata are retained indefinitely. This is so we can recognize and approve any follow-up comments automatically instead of holding them in a moderation queue.",
   "For users that register on our website (if any), we also store the personal information they provide in their user profile. All users can see, edit, or delete their personal information at any time (except they cannot change their username). Website administrators can also see and edit that information."]),
 ("What rights you have over your data", ["If you have an account on this site, or have left comments, you can request to receive an exported file of the personal data we hold about you, including any data you have provided to us. You can also request that we erase any personal data we hold about you. This does not include any data we are obliged to keep for administrative, legal, or security purposes."]),
 ("Where your data is sent", ["Visitor comments may be checked through an automated spam detection service."]),
],
}

NEWS_SLUGS = ["nouvelles", "post-nouveau-site-web", "post-gestnord"]
POST_ORDER = ["post-nouveau-site-web", "post-gestnord"]

def e(s): return html.escape(s, quote=True)

class Ctx:
    def __init__(self, lang, slug):
        self.lang = lang
        self.slug = slug
        self.dir = PAGES[slug]
        self.depth = 1 + (1 if self.dir else 0)
        self.up = "../" * self.depth
        self.langroot = "../" if self.dir else "./"
        self.t = T[lang]
    def page(self, slug):
        d = PAGES[slug]
        return (self.langroot + d) if d else self.langroot
    def other(self, slug=None):
        slug = slug or self.slug
        other = "en" if self.lang == "fr" else "fr"
        return self.up + other + "/" + PAGES[slug]
    def asset(self, p): return self.up + "assets/" + p
    def img(self, p): return self.up + "assets/images/" + p

FB_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21h3z"/></svg>'
LI_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M6.9 8.7H3.6V20h3.3V8.7zM5.3 4a1.9 1.9 0 1 0 0 3.8 1.9 1.9 0 0 0 0-3.8zM20.4 13.6c0-3.1-1.6-4.6-3.8-4.6-1.8 0-2.6 1-3 1.7V8.7H10V20h3.5v-6c0-1.6.3-3.1 2.3-3.1s2 1.8 2 3.2V20h3.5l-.9-6.4z"/></svg>'
PIN_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>'
PHONE_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'
MAIL_ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M20 4H4a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 4-8 5-8-5V6l8 5 8-5v2z"/></svg>'

def social_links():
    return (f'<div class="social"><a class="social-btn" href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_ICON}<span>Facebook</span></a>'
            f'<a class="social-btn" href="{LI}" target="_blank" rel="noopener" aria-label="LinkedIn">{LI_ICON}<span>LinkedIn</span></a></div>')

def head(c, title, desc, extra_class=""):
    canon_fr = c.up + "fr/" + c.dir
    canon_en = c.up + "en/" + c.dir
    return f'''<!DOCTYPE html>
<html lang="{c.t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="alternate" hreflang="fr-CA" href="{canon_fr}">
<link rel="alternate" hreflang="en-CA" href="{canon_en}">
<link rel="icon" href="{c.up}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{c.up}favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="{c.up}favicon-192.png">
<link rel="apple-touch-icon" href="{c.up}apple-touch-icon.png">
<link rel="preload" href="{c.asset("fonts/Manrope3-Bold.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{c.asset("site.css")}">
</head>
<body class="{extra_class}">
<a class="skip" href="#main-content">{c.t["skip"]}</a>
'''

def header(c, overlay=False):
    t = c.t
    other = "en" if c.lang == "fr" else "fr"
    items = "".join(
        '<li><a href="%s"%s>%s</a></li>' % (c.page(s), ' aria-current="page"' if s == c.slug else "", t["nav"][s])
        for s in NAV)
    top = "".join(f'<li><a href="{c.page("divisions")}#{a}">{e(n)}</a></li>' for a, n in t["divisions_top"])
    names = {"fr": "Français", "en": "English (Canada)"}
    lang_top = (f'<nav class="gg-lang" aria-label="{"Langues" if c.lang == "fr" else "Languages"}">'
                f'<a href="{c.page(c.slug)}" lang="{c.lang}" aria-current="true">{names[c.lang]}</a>'
                f'<a href="{c.other()}" lang="{other}" hreflang="{other}-CA">{names[other]}</a></nav>')
    lang_m = (f'<div class="lang lang-mobile"><a href="{c.page(c.slug)}" lang="{c.lang}" aria-current="true">{names[c.lang]}</a><span aria-hidden="true">/</span>'
              f'<a href="{c.other()}" lang="{other}" hreflang="{other}-CA">{names[other]}</a></div>')
    navlabel = "Navigation principale" if c.lang == "fr" else "Main navigation"
    return f'''<div class="topbar"><div class="wrap topbar-inner">
  <div class="gg-drop"><button class="gg-opener" type="button" aria-expanded="false" aria-haspopup="true" aria-controls="gg-menu"><span class="gg-burger" aria-hidden="true"></span><span class="gg-label">LE GROUPE GESTNORD</span></button>
  <ul class="gg-menu" id="gg-menu">{top}</ul></div>
  {lang_top}
</div></div>
<header class="site-header{" header-overlay" if overlay else ""}"><div class="wrap header-inner">
  <a class="logo" href="{c.page("home")}"><img src="{c.img("logo-header.png")}" alt="Groupe GESTNORD Inc." width="700" height="221"></a>
  <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav"><span class="bars" aria-hidden="true"></span><span>{t["menu"]}</span></button>
  <nav id="main-nav" class="main-nav" aria-label="{navlabel}"><ul>{items}</ul>
    {lang_m}
  </nav>
</div></header>
'''

def cta(c):
    t = c.t
    return f'''<section class="cta"><div class="wrap center">
  <h2>{e(t["cta_title"])}</h2><p>{e(t["cta_text"])}</p>
  <a class="btn" href="{c.page("carrieres")}">{e(t["cta_btn"])}</a>
</div></section>
'''

def footer(c):
    t = c.t
    nav = "".join(f'<li><a href="{c.page(s)}">{t["nav"][s]}</a></li>' for s in NAV)
    fd = t["footer_divs"]
    divs = (f'<li><a href="{c.page("home")}">{e(fd[0])}</a></li>'
            f'<li><a href="https://ewmc.ca/" target="_blank" rel="noopener">{e(fd[1])}</a></li>'
            f'<li><a href="https://lesagetransport.ca/" target="_blank" rel="noopener">{e(fd[2])}</a></li>'
            f'<li><a href="https://immofer.ca/" target="_blank" rel="noopener">{e(fd[3])}</a></li>')
    return f'''<footer class="site-footer"><div class="wrap footer-grid">
  <div class="footer-brand"><a href="{c.page("home")}"><img src="{c.img("logo-footer.svg")}" alt="GESTNORD Investissements" width="260" height="94" loading="lazy"></a><p>{e(t["footer_about"])}</p></div>
  <div><h3>{e(t["coords"])}</h3><address><a href="{MAPS}" target="_blank" rel="noopener">34, rue du Camp,<br>Fermont (Québec)<br>G0G1J0</a><br><a href="tel:5142223064">(514) 222-3064</a><br><a href="mailto:info@gestnord.ca">info@gestnord.ca</a></address></div>
  <div><h3>{e(t["contact"])}</h3><ul>{nav}</ul></div>
  <div><h3>{e(t["nos_divisions"])}</h3><ul>{divs}</ul></div>
</div>
<div class="wrap footer-bottom"><span>{e(t["rights"])}</span><a href="{c.page("privacy")}">{e(t["privacy"])}</a><span>{e(t["all_rights"])}</span></div>
</footer>
<script src="{c.asset("site.js")}" defer><\/script>
</body>
</html>
'''

def page_title_bar(c, title, crumbs):
    cr = ' <span aria-hidden="true">/</span> '.join(crumbs)
    return f'<section class="page-title"><div class="wrap"><h1>{e(title)}</h1><p class="crumbs">{cr}</p></div></section>\n'

def crumb_home(c): return f'<a href="{c.page("home")}">{c.t["home_crumb"]}</a>'
def home(c):
    t = c.t
    tiles = ""
    for d in DIVS:
        tiles += f'''<a class="tile" href="{d["url"]}" target="_blank" rel="noopener" style="background-image:url('{c.img(d["bg"])}')">
      <span class="tile-inner"><img src="{c.img(d["logo"])}" alt="{e(t["div_names"][d["key"]])}" width="400" height="400" loading="lazy"><span class="btn btn-light">{e(t["visit"])}</span></span></a>'''
    news = ""
    for slug in POST_ORDER:
        p = t["posts"][slug]
        news += f'''<article class="news-card"><a class="news-thumb" href="{c.page(slug)}"><img src="{c.img(p["img"])}" alt="" width="800" height="600" loading="lazy"><span class="date-badge"><b>{p["day"]}</b>{p["mon"]}</span></a>
      <h3><a href="{c.page(slug)}">{e(p["title"])}</a></h3></article>'''
    about = "".join(f"<p>{e(x)}</p>" for x in t["about"])
    divs = "".join(f'<div class="div-brief"><h3>{e(t["div_names"][k])}</h3><p>{e(v)}</p></div>' for k, v in t["div_home"].items())
    return f'''<section class="hero"><img class="hero-bg" src="{c.img("hero-fermont.jpg")}" alt="" width="1920" height="1067" fetchpriority="high">
  <div class="hero-inner"><img class="hero-logo" src="{c.img("logo-hero.webp")}" alt="Groupe GESTNORD" width="1920" height="523"></div></section>
<section class="tiles"><h1 class="sr-only">Le Groupe GESTNORD Inc.</h1><div class="tiles-grid">{tiles}</div></section>
<section class="join"><div class="wrap join-grid"><h2>{e(t["join_title"])}</h2><div><p>{e(t["join_text"])}</p><a class="btn btn-dark" href="{c.page("carrieres")}"><span aria-hidden="true">→ </span>{e(t["join_btn"])}</a></div></div></section>
<section class="about"><div class="wrap split"><div class="split-media"><img src="{c.img("about-building.jpg")}" alt="" width="1145" height="957" loading="lazy"></div>
  <div class="split-text"><h2>{e(t["about_title"])}</h2>{about}<a class="btn" href="{c.page("contact")}">{e(t["contact_us"])}</a></div></div></section>
<section class="our-divs"><div class="wrap split split-rev"><div class="split-text"><h2>{e(t["our_divisions"])}</h2>{divs}<a class="btn" href="{c.page("divisions")}">{e(t["more_divisions"])}</a></div>
  <div class="split-media"><img src="{c.img("divisions-warehouse.jpg")}" alt="" width="1600" height="1067" loading="lazy"></div></div></section>
<section class="social-sec"><div class="wrap center narrow"><h2>{e(t["social_title"])}</h2><p>{e(t["social_text"])}</p>{social_links()}</div></section>
'''

def divisions(c):
    t = c.t
    tabs = "".join(f'<li><a href="#{a}">{e(n)}</a></li>' for a, n in t["div_tabs"])
    anchors = {"ewmc": "ewmc", "lesage": "lesagetransport", "immofer": "immofer"}
    secs = ""
    for i, d in enumerate(DIVS):
        k = d["key"]
        paras = "".join(f"<p>{e(x)}</p>" for x in t["div_body"][k])
        tel_btn = "5142223064" if k == "immofer" else d["tel"]   # original site: Immofer call button dials the head office
        info = f'''<div class="div-info"><img class="div-logo" src="{c.img(d["wide"])}" alt="{e(t["div_names"][k])}" loading="lazy">
      <h2>{e(t["div_names"][k])}</h2>{paras}
      <ul class="contact-list"><li>{PHONE_ICON}<a href="tel:{d["tel"]}">{d["phone"]}</a></li><li>{MAIL_ICON}<a href="mailto:{d["email"]}">{d["email"]}</a></li><li>{PIN_ICON}<a href="{MAPS}" target="_blank" rel="noopener">{e(t["div_addr"])}</a></li></ul>
      <div class="btn-row"><a class="btn" href="{d["url"]}" target="_blank" rel="noopener">{e(t["website"])}</a><a class="btn" href="tel:{tel_btn}">{e(t["call"])}</a></div></div>'''
        media = f'''<a class="div-media" href="{d["url"]}" target="_blank" rel="noopener"><img src="{c.img(d["bg"])}" alt="{e(t["div_names"][k])}" loading="lazy"></a>'''
        inner = info + media if i % 2 == 0 else media + info
        secs += f'<section class="div-sec{" alt" if i % 2 else ""}" id="{anchors[k]}"><div class="wrap split">{inner}</div></section>\n'
    return (page_title_bar(c, t["nav"]["divisions"], [crumb_home(c), t["nav"]["divisions"]])
            + f'<section class="div-intro"><div class="wrap center narrow"><ul class="tabs">{tabs}</ul><p>{e(t["div_intro"])}</p></div></section>\n'
            + secs)

def news_card(c, slug):
    t = c.t; p = t["posts"][slug]
    return f'''<article class="news-card news-card-list"><a class="news-thumb" href="{c.page(slug)}"><img src="{c.img(p["img"])}" alt="" width="800" height="600" loading="lazy"><span class="date-badge"><b>{p["day"]}</b>{p["mon"]}</span></a>
  <div class="news-body"><h2><a href="{c.page(slug)}">{e(p["title"])}</a></h2><p class="meta"><time datetime="{p["iso"]}">{e(p["date"])}</time> · {e(t["by"])} Adam Normand</p><p>{e(p["excerpt"])}</p><a class="btn btn-sm" href="{c.page(slug)}">{e(t["read_more"])}</a></div></article>'''

def nouvelles(c):
    t = c.t
    cards = "".join(news_card(c, s) for s in POST_ORDER)
    return page_title_bar(c, t["nav"]["nouvelles"], [crumb_home(c), t["nav"]["nouvelles"]]) + f'<section class="news-list"><div class="wrap narrow-lg">{cards}</div></section>\n'

def post(c):
    t = c.t; p = t["posts"][c.slug]
    idx = POST_ORDER.index(c.slug)
    newer = POST_ORDER[idx - 1] if idx > 0 else None
    older = POST_ORDER[idx + 1] if idx < len(POST_ORDER) - 1 else None
    lead = f'<p class="lead"><strong>{e(p["lead"])}</strong></p>' if p.get("lead") else ""
    body = "".join(f"<p>{e(x)}</p>" for x in p["body"])
    navl = f'<a href="{c.page(newer)}">← {e(t["newer"])}: {e(t["posts"][newer]["title"])}</a>' if newer else "<span></span>"
    navr = f'<a href="{c.page(older)}">{e(t["older"])}: {e(t["posts"][older]["title"])} →</a>' if older else "<span></span>"
    navlabel = "Navigation des articles" if c.lang == "fr" else "Post navigation"
    return (page_title_bar(c, t["nav"]["nouvelles"], [crumb_home(c), f'<a href="{c.page("nouvelles")}">{t["nav"]["nouvelles"]}</a>'])
            + f'''<article class="post"><div class="wrap narrow-lg">
  <h1>{e(p["title"])}</h1><p class="meta"><time datetime="{p["iso"]}">{e(p["date"])}</time> · {e(t["by"])} Adam Normand</p>
  <img class="post-img" src="{c.img(p["img"])}" alt="" width="800" height="600">
  {lead}{body}
  <nav class="post-nav" aria-label="{navlabel}">{navl}<a class="btn btn-sm" href="{c.page("nouvelles")}">{e(t["back_list"])}</a>{navr}</nav>
</div></article>
''')

def carrieres(c):
    t = c.t
    tabs = f'<li><a href="#pourquoi">{e(t["car_tabs"][0][1])}</a></li><li><a href="#affichages">{e(t["car_tabs"][1][1])}</a></li>'
    reasons = "".join(f'<div class="reason"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in t["car_reasons"])
    return (page_title_bar(c, t["nav"]["carrieres"], [crumb_home(c), t["nav"]["carrieres"]])
      + f'''<section class="careers-intro"><div class="wrap center narrow"><ul class="tabs">{tabs}</ul>
  <h2>{e(t["car_title"])}</h2><p>{e(t["car_intro"])}</p><p class="muted">{e(t["car_portal_text"])}</p>
  <a class="btn btn-dark" href="{PORTAL}" target="_blank" rel="noopener">{e(t["car_portal_btn"])}</a></div></section>
<section class="why" id="pourquoi"><div class="wrap"><h2 class="center">{e(t["car_why"])}</h2><div class="reasons">{reasons}</div></div></section>
<section class="family"><div class="wrap center narrow"><h2>{e(t["car_family"])}</h2><p>{e(t["car_family_text"])}</p></div></section>
<section class="posted" id="affichages"><div class="wrap center narrow"><h2>{e(t["car_posted"])}</h2><p>{e(t["car_posted_text"])}</p>
  <a class="btn" href="{PORTAL}" target="_blank" rel="noopener">{e(t["car_posted_btn"])}</a></div></section>
''')

def contact(c):
    t = c.t
    intro = "".join(f"<p>{e(x)}</p>" for x in t["contact_intro"])
    social = "".join(f"<p>{e(x)}</p>" for x in t["contact_social"])
    details = f'''<ul class="contact-list big"><li>{PHONE_ICON}<a href="tel:5142223064">(514) 222-3064</a></li><li>{MAIL_ICON}<a href="mailto:info@gestnord.ca">info@gestnord.ca</a></li>
    <li>{PIN_ICON}<a href="{MAPS}" target="_blank" rel="noopener">34, rue du Camp,<br>Fermont (Québec) G0G1J0</a></li></ul>'''
    subj = "Demande%20-%20gestnord.ca" if c.lang == "fr" else "Inquiry%20-%20gestnord.ca"
    return (page_title_bar(c, t["nav"]["contact"], [crumb_home(c), t["nav"]["contact"]])
      + f'''<section class="contact-intro"><div class="wrap center narrow">{intro}</div></section>
<section class="contact-main"><div class="wrap grid-2">
  <div class="card"><h2>{e(t["hq"])}</h2><p class="muted">{e(t["hq_sub"])}</p>{details}<a class="btn btn-sm" href="{MAPS}" target="_blank" rel="noopener">{e(t["directions"])}</a></div>
  <div class="card"><h2>{e(t["write_us"])}</h2><p class="muted">{e(t["write_text"])}</p>
    <p><a class="btn btn-dark" href="mailto:info@gestnord.ca?subject={subj}">{e(t["write_btn"])}</a></p>
    <h2>{e(t["our_social"])}</h2>{social}{social_links()}</div>
</div></section>
''')

def assist(c):
    t = c.t
    return (page_title_bar(c, "Assist", [crumb_home(c), "Assist"])
      + f'''<section class="assist"><div class="wrap center narrow"><h2>{e(t["assist_title"])}</h2><p>{e(t["assist_text"])}</p>
  <p><a class="btn btn-dark" href="mailto:info@gestnord.ca?subject=Assist">{e(t["assist_btn"])}</a> <a class="btn" href="tel:5142223064">(514) 222-3064</a></p></div></section>
''')

def privacy(c):
    title = "Politique de confidentialité" if c.lang == "fr" else "Privacy Policy"
    secs = "".join(f'<h2>{e(h)}</h2>' + "".join(f"<p>{e(p)}</p>" for p in ps) for h, ps in PRIVACY[c.lang])
    return page_title_bar(c, title, [crumb_home(c), title]) + f'<section class="prose"><div class="wrap narrow-lg">{secs}</div></section>\n'

def landing(c):
    t = c.t
    return f'''<main id="main-content" class="landing"><div class="landing-inner">
  <a href="{c.page("home")}"><img src="{c.img("logo-landing.png")}" alt="Le Groupe GESTNORD Inc." width="742" height="282"></a>
  <h1 class="sr-only">{e(t["landing_title"])}</h1>
  <ul class="landing-contact"><li><a href="tel:8774231867">877-423-1867</a></li><li><a href="mailto:info@gestnord.ca">info@gestnord.ca</a></li><li>34, rue du Camp, Fermont (Québec) G0G1C0</li></ul>
  <p><a class="btn btn-light" href="{c.page("home")}">{e(t["landing_enter"])}</a></p>
  <p class="lang"><a href="{c.other()}">{e(t["other_lang"])}</a></p>
</div></main>
'''

TITLES = {
 "fr": {"home": "Entreprise - Groupe GESTNORD Inc.", "divisions": "Divisions - Groupe GESTNORD Inc.", "nouvelles": "Nouvelles - Groupe GESTNORD Inc.",
        "carrieres": "Carrières - Groupe GESTNORD Inc.", "contact": "Contact - Groupe GESTNORD Inc.", "assist": "Assist - Groupe GESTNORD Inc.",
        "privacy": "Politique de confidentialité - Groupe GESTNORD Inc.", "landing": "Le Groupe GESTNORD Inc.",
        "post-nouveau-site-web": "GESTNORD : Nouveau Site Web - Groupe GESTNORD Inc.", "post-gestnord": "GESTNORD : L’expansion vers l’avenir - Groupe GESTNORD Inc."},
 "en": {"home": "Company - Groupe GESTNORD Inc.", "divisions": "Divisions - Groupe GESTNORD Inc.", "nouvelles": "News - Groupe GESTNORD Inc.",
        "carrieres": "Careers - Groupe GESTNORD Inc.", "contact": "Contact - Groupe GESTNORD Inc.", "assist": "Assist - Groupe GESTNORD Inc.",
        "privacy": "Privacy Policy - Groupe GESTNORD Inc.", "landing": "Le Groupe GESTNORD Inc.",
        "post-nouveau-site-web": "GESTNORD: New Website - Groupe GESTNORD Inc.", "post-gestnord": "GESTNORD: Expanding Toward the Future - Groupe GESTNORD Inc."},
}
DESC = {
 "fr": "Le Groupe GESTNORD Inc. est une société de portefeuille diversifiée basée à Fermont et qui sert quelques industries complémentaires dans le nord du Québec, de l’Ontario et du Nunavut.",
 "en": "Le Groupe GESTNORD Inc. is a diversified holding company based in Fermont that serves several complementary industries in northern Quebec, Ontario and Nunavut.",
}

def build_page(lang, slug):
    c = Ctx(lang, slug)
    title = TITLES[lang][slug]
    if slug == "landing":
        out = head(c, title, DESC[lang], "landing-page") + landing(c) + "</body>\n</html>\n"
    else:
        fn = {"home": home, "divisions": divisions, "nouvelles": nouvelles, "carrieres": carrieres, "contact": contact,
              "assist": assist, "privacy": privacy}.get(slug, post)
        body = fn(c)
        out = (head(c, title, DESC[lang], "page-" + slug) + header(c, overlay=(slug == "home"))
               + '<main id="main-content">\n' + body + (cta(c) if slug != "carrieres" else "") + "</main>\n" + footer(c))
    path = os.path.join(ROOT, lang, PAGES[slug], "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(out)
    return path

def redirect(path, target, label):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f'<!DOCTYPE html><html lang="fr-CA"><head><meta charset="utf-8"><title>Redirection</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={target}"><link rel="canonical" href="{target}"></head><body><p><a href="{target}">{label}</a></p></body></html>\n')

NOT_FOUND = '''<!DOCTYPE html>
<html lang="fr-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page introuvable / Page not found - Groupe GESTNORD Inc.</title>
<meta name="robots" content="noindex">
<link rel="icon" href="favicon.ico" sizes="any" id="fav">
<link rel="stylesheet" href="assets/site.css" id="css">
<script>
// GitHub Pages serves /404.html for any missing path; resolve the site root for both
// adamnormand.github.io/ncg-gnor/ and gestnord.ca/.
(function(){var p=location.pathname;var root=(p.indexOf("/ncg-gnor/")===0||p==="/ncg-gnor")?"/ncg-gnor/":"/";
document.getElementById("css").href=root+"assets/site.css";document.getElementById("fav").href=root+"favicon.ico";
window.__root=root;})();
<\/script>
</head>
<body class="page-404">
<main id="main-content" class="landing"><div class="landing-inner nf">
  <h1>Page introuvable</h1><p>La page demandée n'existe pas ou a été déplacée.</p>
  <h2 lang="en">Page not found</h2><p lang="en">The requested page does not exist or has been moved.</p>
  <p><a class="btn btn-light" id="home-fr" href="fr/">Accueil (FR)</a> <a class="btn btn-light" id="home-en" href="en/">Home (EN)</a></p>
</div></main>
<script>(function(){var r=window.__root||"/";document.getElementById("home-fr").href=r+"fr/";document.getElementById("home-en").href=r+"en/";})();<\/script>
</body>
</html>
'''

def main():
    written = []
    for lang in LANGS:
        for slug in PAGES:
            if slug in NEWS_SLUGS:
                continue
            written.append(build_page(lang, slug))
    # News removed: old news/post URLs redirect to the language home
    for lang in LANGS:
        for slug in NEWS_SLUGS:
            redirect(os.path.join(ROOT, lang, PAGES[slug], "index.html"), "../../" + lang + "/", "Accueil / Home")
    redirect(os.path.join(ROOT, "index.html"), "./fr/", "Continuer vers le site / Continue to the site")
    # old WordPress URLs
    redirect(os.path.join(ROOT, "fr", "entreprise", "index.html"), "../", "Entreprise")
    redirect(os.path.join(ROOT, "en", "entreprise", "index.html"), "../", "Company")
    redirect(os.path.join(ROOT, "entreprise", "index.html"), "../fr/", "Entreprise")
    for slug in ["divisions", "nouvelles", "carrieres", "contact", "assist", "politique-de-confidentialite", "landing", "nouveau-site-web", "gestnord"]:
        redirect(os.path.join(ROOT, slug, "index.html"), "../fr/" if slug in ("nouvelles", "nouveau-site-web", "gestnord") else "../fr/" + slug + "/", slug)
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(NOT_FOUND)
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print("built", len(written), "pages")

if __name__ == "__main__":
    main()
