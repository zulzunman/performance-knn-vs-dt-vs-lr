// Tambahkan fungsi ini di bagian script
function formatMemory(memoryInKB) {
    if (memoryInKB < 1) {
        return (memoryInKB * 1024).toFixed(2) + ' B';
    } else if (memoryInKB < 1024) {
        return memoryInKB.toFixed(2) + ' KB';
    } else {
        return (memoryInKB / 1024).toFixed(2) + ' MB';
    }
}

// Update bagian success callback di ajax
success: function (response) {
    $("#file").addClass("d-none");
    $("#chart").removeClass("d-none");
    const models = ["Decision Tree", "KNN", "Linear Regression"];
    
    // Format data untuk grafik
    let accuracy = [
        response.decision.acuracy * 100, 
        response.knn.acuracy * 100, 
        response.linear_regresion.accuracy * 100
    ];
    let memory = [
        response.decision.memory,
        response.knn.memory,
        response.linear_regresion.memory
    ];
    let precision = [
        response.decision.precision * 100,
        response.knn.precision * 100,
        response.linear_regresion.precision * 100
    ];
    let time = [
        response.decision.time,
        response.knn.time,
        response.linear_regresion.time
    ];

    let bestModel = compareModels(models, accuracy, memory, precision, time);
    $("#bestModel").text(bestModel);

    // Update chart options untuk menambahkan formatter
    const memoryChart = new Chart($("#memoryChart"), {
        type: 'bar',
        data: {
            labels: models,
            datasets: [{
                label: 'Memori',
                data: memory,
                backgroundColor: 'rgba(153, 102, 255, 0.2)',
                borderColor: 'rgba(153, 102, 255, 1)',
                borderWidth: 1
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: 'Memori'
                    },
                    ticks: {
                        callback: function(value) {
                            return formatMemory(value);
                        }
                    }
                }
            },
            plugins: {
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            return formatMemory(context.raw);
                        }
                    }
                }
            }
        }
    });

    // ... rest of the charts remain the same ...
}
