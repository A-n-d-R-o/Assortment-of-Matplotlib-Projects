/*
USER INPUT
*/

"use strict";

// autofill data
const defaults = {
    left: -2,
    right: 4,
    bottom: -2,
    top: 10,
    expr: "x**2 - 1",
    lower: -1,
    upper: 3,
    strips: 10,
    rule: 0.5,
};

// load saved data
function load_data() {
    
    for (const key in defaults) {

        const element = document.getElementById(key);
        const save_value = sessionStorage.getItem(key);

        // use saved value if it exists, otherwise use default
        element.value = save_value ?? defaults[key];
    }
}

// save user input
function save_input(event) {
    sessionStorage.setItem(event.target.id, event.target.value)
}

// read in user data from control panel
function input_data() {
    return {
        left:   eval(document.getElementById("left").value),
        right:  eval(document.getElementById("right").value),
        bottom: eval(document.getElementById("bottom").value),
        top:    eval(document.getElementById("top").value),
        expr:   document.getElementById("expr").value,
        lower:  eval(document.getElementById("lower").value),
        upper:  eval(document.getElementById("upper").value),
        strips: eval(document.getElementById("strips").value),
        rule:   eval(document.getElementById("rule").value),
    }
}

load_data();

// auto save changes
for (const key in defaults) {
    const element = document.getElementById(key);
    if (element)
        element.addEventListener("input", save_input);
}

// input validation

// TO DO SOME OTHER TIME