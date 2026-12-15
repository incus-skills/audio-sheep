# SuperCollider — Reference

## Key Patterns

### Section Player (macro/micro split)

```supercollider
var playSection = { |sectionName, gameState|
    var s = Section[sectionName];
    var tempoClock = TempoClock(s[\tempoFrom] / 60);
    var bars = s[\durationBars];
    var rhythm = s[\rhythmPool].choose;
    var chord  = s[\chordPool].choose;
    var filterBar = s[\filterOpenBar].choose;
    // Play the section
};
```

### Non-Isochrony Application

```supercollider
var applyNonIsochrony = { |pattern, deviation|
    var shortIOI = 0.25 * deviation[0];
    var longIOI  = 0.25 * deviation[1];
};
```

### Transition (Kaid)

```supercollider
var transitionTo = { |targetSection|
    var validNext = Grammar[currentSection][\next];
    if (validNext.includes(targetSection)) {
        // Apply Kaid type: crossfade / meander / jump cut
    } else {
        var path = findShortestPath(currentSection, targetSection);
        path.do { |s| transitionTo.(s); };
    }
};
```

## MCP: sclang-mcp

- `sc_render`: offline render to WAV, returns peak/RMS/LUFS
- `sc_play`: realtime playback
