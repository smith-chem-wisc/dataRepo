#!/bin/bash
# suite.sh <repo> <outdir>: Data.Tests in six parallel parts, each on its own copy of the build, plus Seam.Tests.
# Build both test projects in Release first. <outdir> is deleted and made again. For coverage, use dotnet test on the project instead.
cd "$1"; O="$2"; rm -rf "$O"; mkdir -p "$O"; P=tests/PXReprise.Data.Tests/bin/Release
classes=$(grep -rhoE "^(public|internal)( sealed| static| abstract| partial)* class \w+" tests/PXReprise.Data.Tests --include=*.cs | awk '{print $NF}' | sort -u)
i=0; for c in $classes; do k=$((i%6)); f[$k]="${f[$k]}${f[$k]:+|}FullyQualifiedName~.$c."; i=$((i+1)); done
for k in 0 1 2 3 4 5; do rm -rf "$P/part$k"; cp -r "$P/net10.0" "$P/part$k"; done
for k in 0 1 2 3 4 5; do dotnet test "$P/part$k/PXReprise.Data.Tests.dll" --filter "(${f[$k]})&TestCategory!=RealData&TestCategory!=ExternalService" > "$O/p$k.log" 2>&1 & done
dotnet test tests/PXReprise.Seam.Tests -c Release --no-build > "$O/seam.log" 2>&1 &
wait; for l in "$O"/*.log; do echo "== $(basename $l)"; grep -E "^  Failed |^(Passed|Failed)!|No test matches" "$l" | cut -c1-200; done
for k in 0 1 2 3 4 5; do rm -rf "$P/part$k"; done
