 // Función para parsear datos de entrada
        function parseData(input) {
            return input.split(/[,\s]+/).filter(x => x.trim() !== '').map(x => parseFloat(x.trim()));
        }

        // Función para mostrar loading
        function showLoading(elementId) {
            document.getElementById(elementId).innerHTML = `
                <div class="loading">
                    <div class="spinner-border" role="status">
                        <span class="visually-hidden">Cargando...</span>
                    </div>
                    <p class="mt-2">Procesando datos...</p>
                </div>
            `;
            document.querySelector(`#${elementId} .loading`).style.display = 'block';
        }

        // Función para mostrar resultados
        function showResults(elementId, data) {
            const alpha = data.alpha || 0.05;
            const pValueClass = data.p_value < alpha ? 'significant' : 'not-significant';
            
            document.getElementById(elementId).innerHTML = `
                <div class="result-card card mt-3">
                    <div class="card-body">
                        <h5 class="card-title"><i class="fas fa-chart-bar me-2"></i>Resultados</h5>
                        <div class="row">
                            <div class="col-md-6">
                                <p><strong>Estadístico de prueba:</strong> <span class="statistic-value">${data.statistic.toFixed(4)}</span></p>
                                <p><strong>Valor p:</strong> <span class="p-value ${pValueClass}">${data.p_value.toFixed(6)}</span></p>
                                <p><strong>Nivel de significancia (α):</strong> <span class="alpha-value">${alpha}</span></p>
                                ${data.dof ? `<p><strong>Grados de libertad:</strong> ${data.dof}</p>` : ''}
                            </div>
                            <div class="col-md-6">
                                <div class="interpretation">
                                    <h6><i class="fas fa-lightbulb me-2"></i>Interpretación:</h6>
                                    <p class="mb-0">${data.interpretation}</p>
                                </div>
                            </div>
                        </div>
                        ${data.plot ? `
                            <div class="plot-container">
                                <h6><i class="fas fa-chart-line me-2"></i>Visualización:</h6>
                                <img src="data:image/png;base64,${data.plot}" alt="Gráfico de resultados" class="img-fluid">
                            </div>
                        ` : ''}
                    </div>
                </div>
            `;
        }

        // Función para mostrar error
        function showError(elementId, error) {
            document.getElementById(elementId).innerHTML = `
                <div class="error-message mt-3">
                    <h6><i class="fas fa-exclamation-triangle me-2"></i>Error:</h6>
                    <p class="mb-0">${error}</p>
                </div>
            `;
        }

        // Prueba de Wilcoxon
        async function runWilcoxonTest() {
            const sample1 = parseData(document.getElementById('wilcoxon-sample1').value);
            const sample2 = parseData(document.getElementById('wilcoxon-sample2').value);
            
            if (sample1.length === 0 || sample2.length === 0) {
                showError('wilcoxon-results', 'Por favor, ingrese datos válidos para ambas muestras.');
                return;
            }
            
            if (sample1.length !== sample2.length) {
                showError('wilcoxon-results', 'Las muestras deben tener la misma longitud para la prueba de Wilcoxon.');
                return;
            }
            
            showLoading('wilcoxon-results');
            
            try {
                const response = await fetch('/api/wilcoxon', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        sample1: sample1,
                        sample2: sample2,
                        alpha: document.getElementById('significance').value
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    showResults('wilcoxon-results', data);
                } else {
                    showError('wilcoxon-results', data.error || 'Error en el procesamiento de datos.');
                }
            } catch (error) {
                showError('wilcoxon-results', 'Error de conexión: ' + error.message);
            }
        }

        // Prueba de Mann-Whitney
        async function runMannWhitneyTest() {
            const group1 = parseData(document.getElementById('mann-whitney-group1').value);
            const group2 = parseData(document.getElementById('mann-whitney-group2').value);
            
            if (group1.length === 0 || group2.length === 0) {
                showError('mann-whitney-results', 'Por favor, ingrese datos válidos para ambos grupos.');
                return;
            }
            
            showLoading('mann-whitney-results');
            
            try {
                const response = await fetch('/api/mann_whitney', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        sample1: group1,
                        sample2: group2,
                        alpha: document.getElementById('significance').value
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    showResults('mann-whitney-results', data);
                } else {
                    showError('mann-whitney-results', data.error || 'Error en el procesamiento de datos.');
                }
            } catch (error) {
                showError('mann-whitney-results', 'Error de conexión: ' + error.message);
            }
        }

        // Prueba de Kruskal-Wallis
        async function runKruskalWallisTest() {
            const group1 = parseData(document.getElementById('kruskal-group1').value);
            const group2 = parseData(document.getElementById('kruskal-group2').value);
            const group3 = parseData(document.getElementById('kruskal-group3').value);
            
            const groups = [group1, group2, group3].filter(group => group.length > 0);
            
            if (groups.length < 2) {
                showError('kruskal-wallis-results', 'Por favor, ingrese datos válidos para al menos 2 grupos.');
                return;
            }
            
            showLoading('kruskal-wallis-results');
            
            try {
                const response = await fetch('/api/kruskal_wallis', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        groups: groups,
                        alpha: parseFloat(document.getElementById('kruskal-significance').value)
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    showResults('kruskal-wallis-results', data);
                } else {
                    showError('kruskal-wallis-results', data.error || 'Error en el procesamiento de datos.');
                }
            } catch (error) {
                showError('kruskal-wallis-results', 'Error de conexión: ' + error.message);
            }
        }

        // Prueba de Friedman
        async function runFriedmanTest() {
            const group1 = parseData(document.getElementById('friedman-group1').value);
            const group2 = parseData(document.getElementById('friedman-group2').value);
            const group3 = parseData(document.getElementById('friedman-group3').value);
            
            const groups = [group1, group2, group3].filter(group => group.length > 0);
            
            if (groups.length < 2) {
                showError('friedman-results', 'Por favor, ingrese datos válidos para al menos 2 grupos.');
                return;
            }
            
            // Verificar que todos los grupos tengan la misma longitud
            const lengths = groups.map(g => g.length);
            if (new Set(lengths).size > 1) {
                showError('friedman-results', 'Todos los grupos deben tener la misma longitud para la prueba de Friedman.');
                return;
            }
            
            showLoading('friedman-results');
            
            try {
                const response = await fetch('/api/friedman', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        groups: groups,
                        alpha: parseFloat(document.getElementById('friedman-significance').value)
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    showResults('friedman-results', data);
                } else {
                    showError('friedman-results', data.error || 'Error en el procesamiento de datos.');
                }
            } catch (error) {
                showError('friedman-results', 'Error de conexión: ' + error.message);
            }
        }

        // Prueba de Chi-Cuadrado
        async function runChiSquareTest() {
            const matrixText = document.getElementById('chi-square-matrix').value;
            const lines = matrixText.trim().split('\n').filter(line => line.trim() !== '');
            
            if (lines.length < 2) {
                showError('chi-square-results', 'Por favor, ingrese una matriz válida con al menos 2 filas.');
                return;
            }
            
            const observed = [];
            for (let line of lines) {
                const row = line.split(/[,\s]+/).filter(x => x.trim() !== '').map(x => parseFloat(x.trim()));
                if (row.length > 0) {
                    observed.push(row);
                }
            }
            
            if (observed.length < 2) {
                showError('chi-square-results', 'La matriz debe tener al menos 2 filas.');
                return;
            }
            
            showLoading('chi-square-results');
            
            try {
                const response = await fetch('/api/chi_square', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        observed: observed,
                        alpha: parseFloat(document.getElementById('chi-square-significance').value)
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    showResults('chi-square-results', data);
                } else {
                    showError('chi-square-results', data.error || 'Error en el procesamiento de datos.');
                }
            } catch (error) {
                showError('chi-square-results', 'Error de conexión: ' + error.message);
            }
        }

        // Prueba de Kolmogorov-Smirnov
        async function runKolmogorovSmirnovTest() {
            const sample1 = parseData(document.getElementById('ks-sample1').value);
            const sample2 = parseData(document.getElementById('ks-sample2').value);
            
            if (sample1.length === 0 || sample2.length === 0) {
                showError('kolmogorov-smirnov-results', 'Por favor, ingrese datos válidos para ambas muestras.');
                return;
            }
            
            showLoading('kolmogorov-smirnov-results');
            
            try {
                const response = await fetch('/api/kolmogorov_smirnov', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({
                        sample1: sample1,
                        sample2: sample2,
                        alpha: parseFloat(document.getElementById('ks-significance').value)
                    })
                });
                
                const data = await response.json();
                
                if (response.ok) {
                    showResults('kolmogorov-smirnov-results', data);
                } else {
                    showError('kolmogorov-smirnov-results', data.error || 'Error en el procesamiento de datos.');
                }
            } catch (error) {
                showError('kolmogorov-smirnov-results', 'Error de conexión: ' + error.message);
            }
        }

    // Función para copiar ejemplos al portapapeles
    function copyExamples() {
        const examples = {
            'wilcoxon-sample1': '65, 70, 68, 72, 69, 71, 67, 73, 70, 68',
            'wilcoxon-sample2': '72, 75, 73, 78, 74, 76, 71, 79, 75, 73',
            'mann-whitney-group1': '85, 78, 92, 88, 76, 90, 82, 87, 79, 91',
            'mann-whitney-group2': '72, 68, 75, 70, 65, 78, 71, 69, 73, 76',
            'kruskal-group1': '85, 78, 92, 88, 76',
            'kruskal-group2': '72, 68, 75, 70, 65',
            'kruskal-group3': '90, 85, 88, 92, 87',
            'friedman-group1': '7, 8, 6, 9, 7, 8, 6, 9, 7, 8',
            'friedman-group2': '6, 7, 5, 8, 6, 7, 5, 8, 6, 7',
            'friedman-group3': '8, 9, 7, 10, 8, 9, 7, 10, 8, 9',
            'chi-square-matrix': '25, 15\n10, 20',
            'ks-sample1': '25, 30, 35, 28, 32, 27, 33, 29, 31, 34',
            'ks-sample2': '22, 28, 33, 25, 30, 24, 32, 26, 29, 31'
        };

        // Copiar ejemplos a los campos correspondientes
        for (const [elementId, example] of Object.entries(examples)) {
            const element = document.getElementById(elementId);
            if (element) {
                element.value = example;
            }
        }

        // Mostrar notificación de éxito
        const toast = document.createElement('div');
        toast.className = 'alert alert-success position-fixed';
        toast.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
        toast.innerHTML = `
            <i class="fas fa-check-circle me-2"></i>
            <strong>¡Ejemplos copiados!</strong><br>
            Los ejemplos han sido copiados a los campos correspondientes.
        `;
        
        document.body.appendChild(toast);
        
        // Remover la notificación después de 3 segundos
        setTimeout(() => {
            toast.remove();
        }, 3000);

        // Cerrar el modal
        const modal = bootstrap.Modal.getInstance(document.getElementById('helpModal'));
        if (modal) {
            modal.hide();
        }
    }