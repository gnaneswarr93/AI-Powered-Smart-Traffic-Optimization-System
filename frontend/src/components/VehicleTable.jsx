import React from "react";

function VehicleTable({

    vehicleStats

}) {

    return (

        <table
            style={{
                width: "100%",
                marginTop: "20px",
                borderCollapse: "collapse"
            }}
        >

            <thead>

                <tr>

                    <th style={thStyle}>
                        Vehicle Type
                    </th>

                    <th style={thStyle}>
                        Count
                    </th>

                </tr>

            </thead>

            <tbody>

                {vehicleStats &&

                    Object.entries(
                        vehicleStats
                    ).map(

                        ([key, value]) => (

                            <tr key={key}>

                                <td style={tdStyle}>
                                    {key}
                                </td>

                                <td style={tdStyle}>
                                    {value}
                                </td>

                            </tr>
                        )
                    )}

            </tbody>

        </table>
    );
}

const thStyle = {

    border: "1px solid #333",

    padding: "10px",

    background: "#374151"
};

const tdStyle = {

    border: "1px solid #333",

    padding: "10px"
};

export default VehicleTable;