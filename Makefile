.PHONY: build dev clean

build:
	python3 build.py

dev: build
	python3 -m http.server 8000 --directory dist

clean:
	rm -rf dist
