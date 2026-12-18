.PHONY: build test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo: 
	./bin/ara1450 demo
grafico: 
	./bin/ara1450 grafico assets/grafico.svg
serve: 
	./bin/ara1450 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1450 grafico /tmp/ara1450-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1450-grafico-check.svg
	./bin/ara1450 demo > /dev/null
	./bin/ara1450 plan exemplo/plano.json > /dev/null
clean:
	rm -rf target __pycache__ node_modules bin/.ara1450-bin
	find . -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
