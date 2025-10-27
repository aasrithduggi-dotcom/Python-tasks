import numpy as np
import matplotlib.pyplot as plt

def simulate_coin_flips(n):
    outcomes = np.random.choice(['Heads', 'Tails'], size=n)
    heads = np.count_nonzero(outcomes == 'Heads')
    tails = n - heads
    print(f"\nCoin Flip Simulation ({n} flips):")
    print(f"Heads: {heads} | Tails: {tails}")
    print(f"Probability of Heads: {heads/n:.2f}")
    print(f"Probability of Tails: {tails/n:.2f}")
    
    # Optional Visualization
    plt.bar(['Heads', 'Tails'], [heads, tails], color=['gold', 'silver'])
    plt.title('Coin Flip Outcomes')
    plt.xlabel('Outcome')
    plt.ylabel('Frequency')
    plt.show()


def simulate_dice_rolls(n):
    outcomes = np.random.randint(1, 7, size=n)
    counts = np.bincount(outcomes)[1:]  # Ignore index 0
    print(f"\nDice Roll Simulation ({n} rolls):")
    for i in range(6):
        print(f"Face {i+1}: {counts[i]} ({counts[i]/n:.2f})")
    
    # Optional Visualization
    plt.bar(range(1, 7), counts, color='skyblue')
    plt.title('Dice Roll Outcomes')
    plt.xlabel('Dice Face')
    plt.ylabel('Frequency')
    plt.show()


# Example Execution
simulate_coin_flips(100)
simulate_dice_rolls(1000)
