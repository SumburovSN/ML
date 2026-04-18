import numpy
from scipy import stats
import matplotlib.pyplot as plt


def speed_stat():
    speed = [99, 86, 87, 88, 111, 86, 103, 87, 94, 78, 77, 85, 86, 110, 69]
    speed.sort()
    print("The Speed is a sequence of {}".format(speed))
    print("The Mean of Speed is {}".format(numpy.mean(speed)))
    print("The Median of Speed is {}".format(numpy.median(speed)))
    print("The Standard Deviation of Speed is {}".format(numpy.std(speed)))
    print("The Variance of Speed is {}".format(numpy.var(speed)))
    print("The .05 percentile of Speed is {}".format(numpy.percentile(speed, 5)))
    print("The .25 percentile of Speed is {}".format(numpy.percentile(speed, 25)))
    print("The .5 percentile of Speed is {}".format(numpy.percentile(speed, 50)))
    print("The .75 percentile of Speed is {}".format(numpy.percentile(speed, 75)))
    print("The .95 percentile of Speed is {}".format(numpy.percentile(speed, 95)))

    value, count = stats.mode(speed, keepdims=True)
    print("The most frequent value of Speed is {} and it occurs {} times".format(value[0], count[0]))


def uniform_plot():
    x = numpy.random.uniform(0.0, 5.0, 10000)

    plt.hist(x, 100)
    plt.show()


def normal_plot():
    x = numpy.random.normal(3.0, .5, 10000)

    plt.hist(x, 100)
    plt.show()

