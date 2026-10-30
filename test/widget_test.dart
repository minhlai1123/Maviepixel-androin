import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:mavie/main.dart';
import 'package:mavie/widgets/artwork_card.dart';
import 'package:shared_preferences/shared_preferences.dart';

void main() {
  setUp(() {
    SharedPreferences.setMockInitialValues({});
  });

  testWidgets('MAVIE Gallery smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(const MavieApp());

    // Allow asynchronous asset loading in test
    await tester.runAsync(() async {
      await Future.delayed(const Duration(milliseconds: 300));
    });
    await tester.pump();

    // Verify app title is displayed
    expect(find.text('MAVIE'), findsOneWidget);

    // Verify search field is present
    expect(find.byType(TextField), findsOneWidget);

    // Verify visible category chips are present
    expect(find.widgetWithText(ChoiceChip, 'ALL'), findsOneWidget);
    expect(find.widgetWithText(ChoiceChip, 'ANIMALS'), findsOneWidget);
    expect(find.widgetWithText(ChoiceChip, 'NATURE'), findsOneWidget);

    // Verify demo artwork cards are rendered in grid
    expect(find.byType(ArtworkCard), findsWidgets);
  });
}
