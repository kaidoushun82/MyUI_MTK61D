#target illustrator

(function () {
    var src = Folder.selectDialog("AI in");
    if (!src) return;
    var dst = Folder.selectDialog("SVG out");
    if (!dst) return;

    var oldLevel = app.userInteractionLevel;
    app.userInteractionLevel = UserInteractionLevel.DONTDISPLAYALERTS;

    var files = src.getFiles("*.ai");
    var done = 0;
    for (var i = 0; i < files.length; i++) {
        var doc = null;
        try {
            doc = app.open(files[i]);
            var opts = new ExportOptionsSVG();
            opts.cssProperties = SVGCSSPropertyLocation.PRESENTATIONATTRIBUTES;
            opts.fontType = SVGFontType.OUTLINEFONT;     // text -> outlines
            opts.documentEncoding = SVGDocumentEncoding.UTF8;
            opts.coordinatePrecision = 4;
            opts.embedRasterImages = true;
            opts.preserveEditability = false;
            var name = decodeURI(files[i].name).replace(/\.ai$/i, "");
            doc.exportFile(new File(dst.fsName + "/" + name + ".svg"),
                           ExportType.SVG, opts);
            done++;
        } catch (e) {
            $.writeln("FAILED (" + files[i].name + "): " + e);
        } finally {
            if (doc) doc.close(SaveOptions.DONOTSAVECHANGES);
        }
    }
    app.userInteractionLevel = oldLevel;
    alert("Done processing: " + done + " of " + files.length + " files.");
})();
