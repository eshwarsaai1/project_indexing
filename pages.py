variables = {
    "employeeData": {
        "parameters": [
            {
                "name": "empId",
                "type": "path",
                "value": "bind:pageParams.empId"
            }
        ],
        "dataSet": [
            {
                "name": "empId",
                "type": "java.lang.Integer"
            },
            {
                "name": "firstname",
                "type": "java.lang.String"
            },
            {
                "name": "lastname",
                "type": "java.lang.String"
            },
            {
                "name": "street",
                "type": "java.lang.String"
            },
            {
                "name": "city",
                "type": "java.lang.String"
            },
            {
                "name": "state",
                "type": "java.lang.String"
            },
            {
                "name": "zip",
                "type": "java.lang.String"
            },
            {
                "name": "birthdate",
                "type": "java.sql.Date"
            },
            {
                "name": "picurl",
                "type": "java.lang.String"
            },
            {
                "name": "jobTitle",
                "type": "java.lang.String"
            },
            {
                "name": "deptId",
                "type": "java.lang.Integer"
            },
            {
                "name": "username",
                "type": "java.lang.String"
            },
            {
                "name": "password",
                "type": "java.lang.String"
            },
            {
                "name": "role",
                "type": "java.lang.String"
            },
            {
                "name": "managerId",
                "type": "java.lang.Integer"
            },
            {
                "name": "tenantId",
                "type": "java.lang.Integer"
            },
            {
                "name": "department",
                "type": "com.pilot_test.hrdb.Department"
            },
            {
                "name": "employeeByManagerId",
                "type": "com.pilot_test.hrdb.Employee"
            }
        ],
        "category": "wm.ServiceVariable"
    }
}



markup = {
    "tile1": {
        "category": "tile",
        "name": "tile1"
    },
    "picture1": {
        "category": "picture",
        "name": "picture1"
    },
    "label1": {
        "category": "label",
        "caption": "bind:Variables.employeeData.dataSet.firstname",
        "name": "label1"
    },
    "label3": {
        "category": "label",
        "caption": "bind:Variables.employeeData.dataSet.username",
        "name": "label3"
    },
    "label4": {
        "category": "label",
        "caption": "bind:Variables.employeeData.dataSet.zip",
        "name": "label4"
    },
    "button2_1": {
        "category": "button",
        "caption": "Print as PDF",
        "name": "button2_1",
        "iconclass": "glyphicon glyphicon-print"
    },
    "panel6": {
        "category": "panel",
        "name": "panel6",
        "iconclass": "wi wi-account-circle",
        "type": "partial",
        "partialParams": [],
        "content": "orders",
        "Widgets": {
            "tabs1": {
                "category": "tabs",
                "type": "static",
                "name": "tabs1"
            },
            "tabpane1": {
                "category": "tabpane",
                "name": "tabpane1"
            },
            "label1": {
                "category": "label",
                "name": "label1"
            },
            "enviornmentName": {
                "category": "text",
                "name": "enviornmentName",
                "on-change": "enviornmentNameChange($event, widget, newVal, oldVal)"
            },
            "label4": {
                "category": "label",
                "name": "label4"
            },
            "enviornmentTypes": {
                "category": "radioset",
                "name": "enviornmentTypes"
            },
            "terms": {
                "category": "checkbox",
                "caption": "Label",
                "name": "terms"
            },
            "save": {
                "category": "button",
                "caption": "Button",
                "type": "button",
                "name": "save",
                "on-click": "saveClick($event, widget)"
            },
            "container4_1": {
                "category": "container",
                "name": "container4_1",
                "type": "partial",
                "partialParams": [],
                "content": "columns",
                "Widgets": {
                    "createDepartmentForm1": {
                        "category": "form",
                        "dataset": "bind:Variables.HrdbCreateDepartment.dataSet",
                        "name": "createDepartmentForm1",
                        "formWidgets": {
                            "label1": {
                                "category": "label",
                                "caption": "Department Details"
                            },
                            "Department_budget": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "Department_deptCode": {
                                "category": "form-field",
                                "widget": "text"
                            },
                            "Department_deptId": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "Department_location": {
                                "category": "form-field",
                                "widget": "select"
                            },
                            "Department_name": {
                                "category": "form-field",
                                "widget": "text"
                            },
                            "Department_q1": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "Department_q2": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "Department_q3": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "Department_q4": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "Department_tenantId": {
                                "category": "form-field",
                                "widget": "number"
                            },
                            "reset": {
                                "category": "form-action",
                                "type": "reset"
                            },
                            "save": {
                                "category": "form-action",
                                "type": "submit"
                            }
                        }
                    },
                    "label1": {
                        "category": "label",
                        "caption": "Department Details",
                        "name": "label1"
                    },
                    "reset": {
                        "category": "form-action",
                        "type": "reset",
                        "name": "reset",
                        "iconclass": "wi wi-refresh"
                    },
                    "save": {
                        "category": "form-action",
                        "type": "submit",
                        "name": "save",
                        "iconclass": "wi wi-save"
                    }
                },
                "Variables": {
                    "HrdbCreateDepartment": {
                        "parameters": [
                            {
                                "name": "Department",
                                "type": "body"
                            }
                        ],
                        "dataSet": [
                            {
                                "name": "deptId",
                                "type": "java.lang.Integer"
                            },
                            {
                                "name": "name",
                                "type": "java.lang.String"
                            },
                            {
                                "name": "budget",
                                "type": "java.lang.Integer"
                            },
                            {
                                "name": "q1",
                                "type": "java.lang.Integer"
                            },
                            {
                                "name": "q2",
                                "type": "java.lang.Integer"
                            },
                            {
                                "name": "q3",
                                "type": "java.lang.Integer"
                            },
                            {
                                "name": "q4",
                                "type": "java.lang.Integer"
                            },
                            {
                                "name": "deptCode",
                                "type": "java.lang.String"
                            },
                            {
                                "name": "location",
                                "type": "java.lang.String"
                            },
                            {
                                "name": "tenantId",
                                "type": "java.lang.Integer"
                            }
                        ],
                        "category": "wm.ServiceVariable"
                    }
                },
                "Actions": {}
            },
            "tabpane2": {
                "category": "tabpane",
                "name": "tabpane2"
            },
            "label5": {
                "category": "label",
                "name": "label5"
            },
            "vacation_id": {
                "category": "text",
                "name": "vacation_id"
            },
            "vacationName": {
                "category": "label",
                "caption": "",
                "type": "p",
                "name": "vacationName"
            },
            "tabpane3": {
                "category": "tabpane",
                "name": "tabpane3"
            }
        },
        "Variables": {
            "envinorments": {
                "type": "entry",
                "dataSet": [
                    {
                        "name": "name0",
                        "type": "type0"
                    }
                ],
                "category": "wm.Variable"
            },
            "vacationsData": {
                "parameters": [
                    {
                        "name": "id",
                        "type": "path"
                    }
                ],
                "dataSet": [
                    {
                        "name": "id",
                        "type": "java.lang.Integer"
                    },
                    {
                        "name": "startDate",
                        "type": "java.sql.Date"
                    },
                    {
                        "name": "endDate",
                        "type": "java.sql.Date"
                    },
                    {
                        "name": "empId",
                        "type": "java.lang.Integer"
                    },
                    {
                        "name": "tenantId",
                        "type": "java.lang.Integer"
                    },
                    {
                        "name": "status",
                        "type": "java.lang.String"
                    },
                    {
                        "name": "type",
                        "type": "java.lang.String"
                    },
                    {
                        "name": "employee",
                        "type": "com.pilot_test.hrdb.Employee"
                    }
                ],
                "category": "wm.ServiceVariable"
            }
        },
        "Actions": {}
    }
}