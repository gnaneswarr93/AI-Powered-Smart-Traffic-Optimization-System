import React from "react";

import {

    LineChart,

    Line,

    XAxis,

    YAxis,

    Tooltip,

    CartesianGrid

} from "recharts";

function TrafficChart({ data }) {

    return (

        <div
            style={{
                background: "#1F2937",
                padding: "20px",
                borderRadius: "12px"
            }}
        >

            <LineChart

                width={900}

                height={350}

                data={data}

            >

                <CartesianGrid
                    stroke="#444"
                />

                <XAxis
                    dataKey="time"
                    stroke="#FFFFFF"
                />

                <YAxis
                    stroke="#FFFFFF"
                />

                <Tooltip />

                <Line

                    type="monotone"

                    dataKey="vehicles"

                    stroke="#00FFAA"

                    strokeWidth={3}

                    dot={false}

                    activeDot={{
                        r: 6
                    }}

                    isAnimationActive={true}
                />

            </LineChart>

        </div>
    );
}

export default TrafficChart;