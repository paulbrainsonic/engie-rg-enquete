.PHONY: install tests decouverte engie ads advocacy partenaires concurrents ecoute presse tables budget

install:
	bash outils/installer_outils.sh

tests:
	python -m pytest -q

decouverte:
	python -m enquete discover --groupe tous

engie:
	python -m enquete collect owned --groupe cible

ads:
	python -m enquete collect ads --groupe cible
	python -m enquete collect ads --groupe partenaire --details-linkedin 10
	python -m enquete collect ads --groupe concurrent --details-linkedin 20

advocacy:
	python -m enquete collect advocacy

partenaires:
	python -m enquete collect owned --groupe partenaire --plateformes instagram,tiktok,linkedin --top-commentaires 10

concurrents:
	python -m enquete collect owned --groupe concurrent

ecoute:
	python -m enquete collect listening --cercle 2
	python -m enquete collect listening --cercle 3

presse:
	python -m enquete collect press
	python -m enquete collect articles
	python -m enquete collect pages
	python -m enquete collect wayback

tables:
	python -m enquete metrics

budget:
	python -m enquete budget
