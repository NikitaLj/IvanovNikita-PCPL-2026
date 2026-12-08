package main

import (
	"bufio"
	"fmt"
	"math"
	"os"
	"strconv"
	"strings"
)

func getCoefficient(name string, args []string, idx int, reader *bufio.Reader) float64 {
	if idx < len(args) {
		v, err := strconv.ParseFloat(strings.TrimSpace(args[idx]), 64)
		if err == nil {
			return v
		}
		fmt.Printf("%s=%q некорректно, повторите: ", name, args[idx])
	}
	for {
		fmt.Printf("%s = ", name)
		line, err := reader.ReadString('\n')
		if err != nil {
			continue
		}
		line = strings.TrimSpace(line)
		v, err := strconv.ParseFloat(line, 64)
		if err != nil {
			fmt.Printf("Не число, повторите: ")
			continue
		}
		return v
	}
}

func Biquadratic(a, b, c float64) []float64 {
	var xs []float64

	if a == 0 {
		if b == 0 {
			return nil
		}
		t := -c / b
		if t < 0 {
			return nil
		}
		if t == 0 {
			return []float64{0}
		}
		s := math.Sqrt(t)
		return []float64{-s, s}
	}

	d := b*b - 4*a*c
	fmt.Printf("D = %g\n", d)

	if d < 0 {
		return nil
	}

	var ts []float64
	if d == 0 {
		ts = []float64{-b / (2 * a)}
	} else {
		s := math.Sqrt(d)
		ts = []float64{(-b + s) / (2 * a), (-b - s) / (2 * a)}
	}

	for _, t := range ts {
		switch {
		case t > 0:
			s := math.Sqrt(t)
			xs = append(xs, -s, s)
		case t == 0:
			xs = append(xs, 0)
		}
	}
	return xs
}

func main() {
	reader := bufio.NewReader(os.Stdin)
	args := os.Args[1:]

	a := getCoefficient("A", args, 0, reader)
	b := getCoefficient("B", args, 1, reader)
	c := getCoefficient("C", args, 2, reader)

	fmt.Printf("\n%gx⁴ + %gx² + %g = 0\n", a, b, c)

	roots := Biquadratic(a, b, c)

	if len(roots) == 0 {
		fmt.Println("Корней нет")
		return
	}
	for i, x := range roots {
		fmt.Printf("x%d = %g\n", i+1, x)
	}
}
