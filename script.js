

// ===============================
// SolarGuard AI Dashboard
// ===============================

document.addEventListener("DOMContentLoaded", function () {

    // ============================
    // Animated Cards
    // ============================

    animateNumber(".green h1",95,"%");
    animateNumber(".blue h1",490,"");
    animateNumber(".orange h1",18,"");
    animateNumber(".red h1",4,"");

    function animateNumber(selector,target,symbol){

        let element=document.querySelector(selector);

        if(!element) return;

        let value=0;

        let timer=setInterval(function(){

            value++;

            element.innerHTML=value+symbol;

            if(value>=target){

                clearInterval(timer);

            }

        },20);

    }


    // ============================
    // Pie Chart
    // ============================

    let pie=document.getElementById("pieChart");

    if(pie){

        new Chart(pie,{

            type:"doughnut",

            data:{

                labels:[
                    "Healthy",
                    "Warning",
                    "Critical"
                ],

                datasets:[{

                    data:[468,18,4],

                    backgroundColor:[
                        "#2ECC71",
                        "#F39C12",
                        "#E74C3C"
                    ]

                }]

            },

            options:{

                responsive:true,

                plugins:{

                    legend:{
                        position:"bottom"
                    }

                }

            }

        });

    }



    // ============================
    // Voltage Chart
    // ============================

    let line=document.getElementById("lineChart");

    if(line){

        new Chart(line,{

            type:"line",

            data:{

                labels:[
                    "0",
                    "10",
                    "20",
                    "30",
                    "40",
                    "50",
                    "60",
                    "70"
                ],

                datasets:[{

                    label:"Voltage",

                    data:[
                        4.20,
                        4.18,
                        4.15,
                        4.11,
                        4.08,
                        4.03,
                        3.99,
                        3.95
                    ],

                    fill:false,

                    borderColor:"#2196F3",

                    tension:.4

                }]

            },

            options:{

                responsive:true,

                scales:{

                    y:{

                        beginAtZero:false

                    }

                }

            }

        });

    }


    // ============================
    // Welcome Popup
    // ============================

    setTimeout(function(){

        alert("✅ AI Analysis Completed Successfully!");

    },800);

});