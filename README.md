# AI Smart Garden Optimization

## Overview

An artificial intelligence application designed to predict plant watering requirements and optimize irrigation routes using machine learning and heuristic search algorithms.

## AI Algorithms

### Perceptron

- Binary classification of plant watering requirements.
- Training using Excel datasets.
- 70% training and 30% testing data split.
- Configurable target accuracy and maximum epochs.
- Weight adjustment and error calculation.
- Training loss and accuracy visualization.

### Simulated Annealing

- Irrigation route optimization.
- Minimization of travel distance, missed plants, and unnecessary watering.
- Neighbor generation using swapping, replacement, and sequence reversal.
- Configurable temperature and cooling rate.
- Optimization history and cost visualization.

## Features

- Interactive graphical user interface.
- Excel dataset loading.
- Plant watering prediction based on soil moisture, last watering, and plant type.
- Interactive garden simulation.
- Watering route visualization.
- Training and optimization performance graphs.

## Technologies

- Python
- Tkinter
- OpenPyXL
- Matplotlib
- Machine Learning
- Heuristic Search

## Project Structure

- `per.py` — Perceptron model, training, prediction, and main GUI.
- `sa.py` — Simulated Annealing algorithm and cost calculation.
- `SAgui.py` — Interactive garden simulation and optimization interface.

## Installation

Install the required libraries:

`python -m pip install openpyxl matplotlib`

Run the application:

`python per.py`

Provide an Excel dataset containing three numerical input features and a binary watering label (0 or 1). A training dataset is not included in the current project archive.

## Project Purpose

This educational project demonstrates how machine learning and optimization algorithms can be combined to simulate intelligent irrigation planning and efficient resource management.

## Application workflow

![Smart garden architecture](docs/architecture.svg)

## Reproducible demo and tests

```sh
python -m pip install -r requirements.txt
python scripts/create_demo_dataset.py
python -m unittest discover -s tests -v
python per.py
```

Select the generated `demo_plants.xlsx` in the application. Its labels follow a synthetic educational rule and are not agricultural advice. CI runs the model tests headlessly (including invalid datasets and single-plant routes). The GUI requires Python with Tkinter and a desktop display.
