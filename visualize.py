import matplotlib.pyplot as plt
import numpy as np

def plot_error_rate_comparison(avg_no_eve, avg_with_eve):
    """Bar chart: error rate with vs without eavesdropper."""
    labels = ['No Eavesdropper', 'With Eavesdropper (Eve)']
    values = [avg_no_eve * 100, avg_with_eve * 100]
    colors = ['#2ecc71', '#e74c3c']

    plt.figure(figsize=(8, 5))
    bars = plt.bar(labels, values, color=colors, width=0.4, edgecolor='black')

    for bar, val in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 0.5,
                 f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')

    plt.axhline(y=25, color='orange', linestyle='--',
                linewidth=1.5, label='25% Detection Threshold')
    plt.xlabel('Scenario', fontsize=12)
    plt.ylabel('Error Rate (%)', fontsize=12)
    plt.title('BB84 Error Rate: With vs Without Eavesdropper', fontsize=14)
    plt.ylim(0, 50)
    plt.legend()
    plt.tight_layout()
    plt.savefig('error_rate_comparison.png', dpi=150)
    plt.show()
    print("✅ Saved: error_rate_comparison.png")

def plot_error_distribution(no_eve_errors, with_eve_errors):
    """Line graph showing error spread across trials."""
    trials = range(1, len(no_eve_errors) + 1)

    plt.figure(figsize=(10, 5))
    plt.plot(trials, [e*100 for e in no_eve_errors],
             color='#2ecc71', label='No Eavesdropper', linewidth=2)
    plt.plot(trials, [e*100 for e in with_eve_errors],
             color='#e74c3c', label='With Eavesdropper', linewidth=2)
    plt.axhline(y=25, color='orange', linestyle='--',
                linewidth=1.5, label='25% Threshold')

    plt.xlabel('Trial Number', fontsize=12)
    plt.ylabel('Error Rate (%)', fontsize=12)
    plt.title('Error Rate Across Multiple BB84 Trials', fontsize=14)
    plt.legend()
    plt.tight_layout()
    plt.savefig('error_distribution.png', dpi=150)
    plt.show()
    print("✅ Saved: error_distribution.png")

def plot_security_comparison():
    """Bar chart: Quantum BB84 vs Classical RSA."""
    categories = ['Key Security', 'Eavesdrop\nDetection',
                  'Quantum\nResistance', 'Future\nProof']
    classical  = [70, 10, 20, 30]
    quantum    = [95, 99, 99, 98]
    x = np.arange(len(categories))
    width = 0.3

    plt.figure(figsize=(9, 5))
    plt.bar(x - width/2, classical, width, label='Classical RSA',
            color='#3498db', edgecolor='black')
    plt.bar(x + width/2, quantum,   width, label='Quantum BB84',
            color='#e74c3c', edgecolor='black')

    plt.xticks(x, categories, fontsize=11)
    plt.ylabel('Security Score (%)', fontsize=12)
    plt.title('Security Comparison: Classical RSA vs Quantum BB84', fontsize=14)
    plt.ylim(0, 110)
    plt.legend()
    plt.tight_layout()
    plt.savefig('security_comparison.png', dpi=150)
    plt.show()
    print("✅ Saved: security_comparison.png")