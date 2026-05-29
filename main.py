import random
import matplotlib.pyplot as plt

class RandomProbabilitySimulator:
    def __init__(self):
        self.probabilities = []

    def add_probability(self, probability):
        self.probabilities.append(probability)

    def simulate(self, num_iterations):
        results = {i: 0 for i in range(len(self.probabilities))}
        for _ in range(num_iterations):
            random_number = random.random()
            cumulative_probability = 0
            for i, probability in enumerate(self.probabilities):
                cumulative_probability += probability
                if random_number <= cumulative_probability:
                    results[i] += 1
                    break
        return results

    def plot_results(self, results):
        plt.bar(results.keys(), results.values())
        plt.xlabel('Event')
        plt.ylabel('Frequency')
        plt.title('Random Probability Simulator Results')
        plt.show()

simulator = RandomProbabilitySimulator()
simulator.add_probability(0.2)
simulator.add_probability(0.3)
simulator.add_probability(0.5)
results = simulator.simulate(10000)
print(results)
simulator.plot_results(results)

def calculate_expected_value(probabilities):
    expected_value = 0
    for i, probability in enumerate(probabilities):
        expected_value += i * probability
    return expected_value

def calculate_variance(probabilities):
    expected_value = calculate_expected_value(probabilities)
    variance = 0
    for i, probability in enumerate(probabilities):
        variance += (i - expected_value) ** 2 * probability
    return variance

print(calculate_expected_value([0.2, 0.3, 0.5]))
print(calculate_variance([0.2, 0.3, 0.5]))