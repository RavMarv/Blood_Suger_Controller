// based on live demo in https://www.chartjs.org/docs/latest/samples/line/line.html

function referenceLine(label) {
  return {
    label: label, data: [], borderColor: "#334155",
    borderDash: [8, 5], pointRadius: 1, order: -1
  };
}

function controllerLines(reference) {
  return [
    { label: "P", data: [], borderColor: "#0d9488" },
    { label: "PD", data: [], borderColor: "#2563eb" },
    { label: "PID", data: [], borderColor: "#d97706" },
    referenceLine(reference)
  ];
}

function makeChart(id, yTitle, datasets) {
  const config = {
    type: "line",
    data: { datasets: datasets },
    options: {
      maintainAspectRatio: false,
      animation: false,
      scales: {
        x: { type: "linear", title: { display: true, text: "Elapsed time (s)" } },
        y: { title: { display: true, text: yTitle } }
      }
    }
  };
  return new Chart(id, config);
}

const voltage = makeChart("voltage-plot", "Voltage (V)", controllerLines("Reference"));
const insulin = makeChart("insulin-plot", "Insulin (mU/min)", controllerLines("Basal"));
const glucose = makeChart("glucose-plot", "Glucose (mg/dL)", [
  { label: "Patient", data: [], borderColor: "#7c3aed" },
  referenceLine("Target")
]);
const message = document.getElementById("plot-status");

function updateChart(chart, times, lines) {
  chart.data.labels = times;
  for (let i = 0; i < lines.length; i++) {
    chart.data.datasets[i].data = lines[i];
  }
  chart.update();
}

async function refresh() {
  try {
    const response = await fetch("/measurements", { cache: "no-store" });
    if (!response.ok) throw new Error("HTTP " + response.status);

    const data = await response.json();
    const rows = data.rows;
    const times = rows.map(row => row[0]);
    message.textContent = `${data.patient} | Selected controller: ${data.active} | Simulation only`;
    if (!data.adcCalibrated) {
      message.textContent += " | Uncalibrated ADC: voltages and insulin rates are estimates";
    }

    // row = [seconds, four pin voltages, three insulin rates, patient glucos]
    updateChart(voltage, times, [
      rows.map(row => row[1]), rows.map(row => row[2]),
      rows.map(row => row[3]), rows.map(row => row[4])
    ]);
    updateChart(insulin, times, [
      rows.map(row => row[5]), rows.map(row => row[6]),
      rows.map(row => row[7]), times.map(() => data.basal)
    ]);
    updateChart(glucose, times, [
      rows.map(row => row[8]), times.map(() => data.target)
    ]);

    const voltageStatus = document.getElementById("voltage-status");
    const insulinStatus = document.getElementById("insulin-status");
    const glucoseStatus = document.getElementById("glucose-status");
    if (rows.length === 0) {
      voltageStatus.textContent = "Waiting for voltage readings...";
      insulinStatus.textContent = `Basal: ${data.basal} mU/min`;
      glucoseStatus.textContent = `Target: ${data.target} mg/dL`;
    } else {
      const last = rows[rows.length - 1];
      voltageStatus.textContent =
        `P (GPIO${data.pins.P}): ${last[1]} V | PD (GPIO${data.pins.PD}): ${last[2]} V | ` +
        `PID (GPIO${data.pins.PID}): ${last[3]} V | Reference (GPIO${data.referencePin}): ${last[4]} V`;
      insulinStatus.textContent =
        `P: ${last[5]} | PD: ${last[6]} | PID: ${last[7]} | Basal: ${data.basal} mU/min`;
      const reading = last[8] === null ? "Waiting for patient simulation" : `Patient: ${last[8]} mg/dL`;
      glucoseStatus.textContent = `${reading} | Target: ${data.target} mg/dL`;
    }
  }
  catch (error) {
    message.textContent = `Cannot load measurements: ${error.message}. Retrying...`;
  }
  setTimeout(refresh, 1000);
}

refresh();
