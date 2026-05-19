import React, {

    useEffect,

    useState

} from "react";

import StatsCard from "./StatsCard";

import TrafficChart from "./TrafficChart";

import VehicleTable from "./VehicleTable";

function Dashboard() {

    const [stats, setStats] =
        useState({});

    const [chartData, setChartData] =
        useState([]);

    useEffect(() => {

        const fetchStats = async () => {

            try {

                const response =
                    await fetch(
                        "http://127.0.0.1:8000/stats"
                    );

                const data =
                    await response.json();

                setStats(data);

                // Update realtime chart
                setChartData(prev => [

                    ...prev.slice(-20),

                    {

                        time: new Date()
                            .toLocaleTimeString(),

                        vehicles:
                            data.vehicle_count
                    }
                ]);

            } catch (error) {

                console.log(error);
            }
        };

        // Initial fetch
        fetchStats();

        // Fetch every 3 sec
        const interval = setInterval(

            fetchStats,

            3000
        );

        return () =>
            clearInterval(interval);

    }, []);

    return (

        <div
            style={{
                background: "#111827",
                minHeight: "100vh",
                color: "white",
                padding: "30px"
            }}
        >

            <h1>
                AI Smart Traffic
                Control Center
            </h1>

            {/* Analytics Cards */}

            <div
                style={{
                    display: "flex",
                    gap: "20px",
                    marginTop: "30px"
                }}
            >

                <StatsCard
                    title="Vehicle Count"
                    value={
                        stats.vehicle_count
                    }
                />

                <StatsCard
                    title="Traffic Density"
                    value={
                        stats.density
                    }
                />

                <StatsCard
                    title="Green Signal Time"
                    value={
                        stats.green_signal_time
                    }
                />

            </div>

            {/* Realtime Chart */}

            <div
                style={{
                    marginTop: "50px"
                }}
            >

                <h2>
                    Realtime Traffic
                    Analytics
                </h2>

                <TrafficChart
                    data={chartData}
                />

            </div>

            {/* Vehicle Statistics */}

            <div
                style={{
                    marginTop: "50px"
                }}
            >

                <h2>
                    Vehicle Statistics
                </h2>

                <VehicleTable
                    vehicleStats={
                        stats.vehicle_stats
                    }
                />

            </div>

            {/* Lane Analysis */}

            <div
                style={{
                    marginTop: "50px"
                }}
            >

                <h2>
                    Lane Analysis
                </h2>

                <pre
                    style={{
                        background: "#1F2937",
                        padding: "20px",
                        borderRadius: "12px"
                    }}
                >

                    {JSON.stringify(

                        stats.lane_analysis,

                        null,

                        2
                    )}

                </pre>

            </div>

            {/* Emergency Detection */}

            <div
                style={{
                    marginTop: "50px"
                }}
            >

                <h2>
                    Emergency Vehicle
                    Detection
                </h2>

                <h1>

                    {stats.emergency_detected
                        ? "YES"
                        : "NO"}

                </h1>

            </div>

        </div>
    );
}

export default Dashboard;