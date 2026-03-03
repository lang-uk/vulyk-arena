$(function () {
    var template = Handlebars.compile($('#judgeme_template').html()),
        output = $("#out"),
        selectedJudgment = null,
        currentData = null;

    function serialize_form() {
        return {
            judgment: selectedJudgment,
            left_system: currentData.left_system,
            right_system: currentData.right_system
        };
    }

    $(document.body).on("vulyk.next", function (e, data) {
        selectedJudgment = null;
        currentData = data.result.task.data;
        $(".mark-errors strong").removeClass("text-danger");
        output.html(template(currentData));

        $(".judgment-btn").on("click", function () {
            $(".judgment-btn").removeClass("active btn-system1 btn-tie btn-system2 btn-bad");
            $(this).addClass("active");
            selectedJudgment = $(this).data("value");

            if (selectedJudgment === "system1") {
                $(this).addClass("btn-system1");
                $("#panel-system1").addClass("panel-selected");
                $("#panel-system2").removeClass("panel-selected");
            } else if (selectedJudgment === "system2") {
                $(this).addClass("btn-system2");
                $("#panel-system2").addClass("panel-selected");
                $("#panel-system1").removeClass("panel-selected");
            } else if (selectedJudgment === "bad_data") {
                $(this).addClass("btn-bad");
                $("#panel-system1").removeClass("panel-selected");
                $("#panel-system2").removeClass("panel-selected");
            } else {
                $(this).addClass("btn-tie");
                $("#panel-system1").removeClass("panel-selected");
                $("#panel-system2").removeClass("panel-selected");
            }
        });
    }).on("vulyk.save", function (e, callback) {
        if (selectedJudgment) {
            callback(serialize_form());
        } else {
            $("a#save-button, a#skip-button").removeClass("disabled");
            $(".mark-errors strong").addClass("text-danger");
        }
    }).on("vulyk.skip", function (e, callback) {
        callback();
    });
});
