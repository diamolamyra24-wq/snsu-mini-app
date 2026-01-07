import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { IonicModule } from '@ionic/angular';

// Ionicons
import {
  peopleOutline,
  documentOutline,
  personOutline,
  peopleCircleOutline,
  manOutline
} from 'ionicons/icons';

@Component({
  selector: 'app-administration',
  standalone: true,
  imports: [IonicModule, CommonModule, RouterModule],
  templateUrl: './administration.page.html',
  styleUrls: ['./administration.page.scss']
})
export class AdministrationPage {
  // Icons used in the template
  icons = {
    peopleOutline,
    documentOutline,
    personOutline,
    peopleCircleOutline,
    manOutline
  };
}
