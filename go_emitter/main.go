package main

import (
	"encoding/json"
	"flag"
	"fmt"
	"io/ioutil"
	"os"
	"gopkg.in/yaml.v3"
)

type CIR struct {
	Name     string                 `json:"name" yaml:"name"`
	Metric   map[string]interface{} `json:"metric" yaml:"metric"`
	Threshold map[string]interface{} `json:"threshold" yaml:"threshold"`
	Window   map[string]interface{} `json:"window" yaml:"window"`
	Budget   map[string]interface{} `json:"budget" yaml:"budget"`
	Meta     map[string]interface{} `json:"meta" yaml:"meta"`
}

func main() {
	input := flag.String("input", "", "Input CIR JSON file")
	output := flag.String("output", "", "Output YAML file")
	flag.Parse()

	if *input == "" || *output == "" {
		fmt.Println("Usage: emitter -input cir.json -output cir.yaml")
		os.Exit(1)
	}

	data, err := ioutil.ReadFile(*input)
	if err != nil {
		panic(err)
	}
	var cir CIR
	err = json.Unmarshal(data, &cir)
	if err != nil {
		panic(err)
	}
	yamlData, err := yaml.Marshal(map[string]interface{}{"slo": cir})
	if err != nil {
		panic(err)
	}
	err = ioutil.WriteFile(*output, yamlData, 0644)
	if err != nil {
		panic(err)
	}
	fmt.Printf("Emitted YAML to %s\n", *output)
}
