// based on live demo in https://www.chartjs.org/docs/latest/samples/line/line.html

const data = {
  datasets: [{
    label: "Glucose (mg/dL)",
    data: [],
    borderColor: "#0d9488",
    backgroundColor: "#0d948822",
    fill: true
  }]
};

const config = {
  type: "line",
  data: data,
  options: {
    maintainAspectRatio: false,
    animation: false,
    scales: {
      x: { type: "linear", title: { display: true, text: "Time (min)" } }
    }
  }
};

const chart = new Chart("glucose-plot", config);
const message = document.getElementById("plot-status");

async function refresh() {
  try {
    const response = await fetch("/measurements", { cache: "no-store" });
    if (!response.ok) throw new Error("HTTP " + response.status);

    const points = await response.json();
    data.datasets[0].data = points;
    chart.update();

    if (points.length > 0) {
      const last = points[points.length - 1];
      message.textContent = `Latest: ${last[0]} min, ${last[1]} mg/dL`;
    } else {
      message.textContent = "Waiting for a terminal point, for example: 12.5 123.4";
    }
  }
  catch (error) {
    message.textContent = `Cannot load measurements: ${error.message}. Retrying...`;
  }
  setTimeout(refresh, 1000);
}

refresh();
