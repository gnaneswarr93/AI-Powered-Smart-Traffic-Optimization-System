import React from "react";

function StatsCard({

    title,

    value

}) {

    return (

        <div
            style={{

                background: "#1F2937",

                padding: "20px",

                borderRadius: "12px",

                width: "250px",

                boxShadow:
                    "0px 4px 12px rgba(0,0,0,0.3)"
            }}
        >

            <h3>{title}</h3>

            <h1>{value}</h1>

        </div>
    );
}

export default StatsCard;